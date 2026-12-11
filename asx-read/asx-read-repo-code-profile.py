#!/usr/bin/env python3
"""
asx-read repo code profile

ASX-native clean-room repo/codebase architecture mapper.

Inspired by public architecture-analysis patterns:
- dependency graph
- reverse dependencies
- blast radius
- security candidates
- pattern / anti-pattern candidates
- markdown / wiki-link graph
- JSON + Markdown exports

No external repo code is copied or imported.
This is a deterministic local analyzer for asx-read's repo lane.

Role: DERIVATIVE_REPO_MAP, not source.
"""

from __future__ import annotations

import ast
import csv
import hashlib
import json
import math
import os
import re
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable, Any


VERSION = "asx-read-repo-code-profile-v1"

CODE_EXTS = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs",
    ".java", ".go", ".rs", ".rb", ".php", ".vue", ".svelte",
    ".c", ".h", ".cpp", ".cc", ".cxx", ".hpp", ".hh", ".hxx",
    ".cs", ".swift", ".html", ".htm", ".xhtml", ".sh", ".bash", ".zsh",
}

MARKDOWN_EXTS = {".md", ".markdown", ".mdx", ".txt"}

SKIP_DIRS = {
    ".git", "node_modules", ".next", "dist", "build", "coverage",
    "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache",
    ".venv", "venv", "env", ".cache", ".turbo", ".parcel-cache",
    "target", "vendor", "tmp", "temp",
}

MAX_READ_BYTES = 2_000_000

SECRET_PATTERNS = [
    ("OPENAI_KEY", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("GENERIC_API_KEY", re.compile(r"(?i)\b(api[_-]?key|secret|token|password)\b\s*[:=]\s*['\"][^'\"]{12,}['\"]")),
    ("AWS_ACCESS_KEY", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("PRIVATE_KEY", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |)?PRIVATE KEY-----")),
]

SECURITY_PATTERNS = [
    ("DANGEROUS_EVAL", re.compile(r"\beval\s*\(")),
    ("DANGEROUS_EXEC", re.compile(r"\bexec\s*\(")),
    ("SHELL_TRUE", re.compile(r"shell\s*=\s*True")),
    ("INNER_HTML", re.compile(r"\.innerHTML\s*=")),
    ("DOCUMENT_WRITE", re.compile(r"\bdocument\.write\s*\(")),
    ("SQL_STRING_INTERPOLATION", re.compile(r"(?i)(select|insert|update|delete).*(\+|f['\"]|`.*\$\{)")),
    ("DEBUG_PRINT", re.compile(r"\b(console\.log|print|puts|fmt\.Println)\s*\(")),
]

IMPORT_RE = re.compile(
    r"""(?mx)
    ^\s*import\s+(?:[^'"]+\s+from\s+)?['"](?P<imp1>[^'"]+)['"] |
    ^\s*export\s+[^'"]+\s+from\s+['"](?P<imp2>[^'"]+)['"] |
    \brequire\s*\(\s*['"](?P<imp3>[^'"]+)['"]\s*\) |
    \bimport\s*\(\s*['"](?P<imp4>[^'"]+)['"]\s*\)
    """
)

FUNC_RE = re.compile(
    r"""(?mx)
    ^\s*(?:export\s+)?(?:async\s+)?function\s+(?P<jsfunc>[A-Za-z_$][\w$]*)\s*\( |
    ^\s*(?:export\s+)?(?:const|let|var)\s+(?P<arrow>[A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?\([^)]*\)\s*=> |
    ^\s*(?:export\s+)?class\s+(?P<class>[A-Za-z_$][\w$]*)\b |
    ^\s*func\s+(?P<gofunc>[A-Za-z_]\w*)\s*\( |
    ^\s*fn\s+(?P<rustfunc>[A-Za-z_]\w*)\s*\(
    """
)

WIKI_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


@dataclass
class FileProfile:
    path: str
    language: str
    size_bytes: int
    loc: int
    functions: list[str]
    imports: list[str]
    resolved_dependencies: list[str]
    unresolved_imports: list[str]
    security_candidates: list[dict[str, Any]]
    pattern_candidates: list[str]
    anti_pattern_candidates: list[str]
    fan_in: int = 0
    fan_out: int = 0
    blast_radius_count: int = 0


def is_skipped(path: Path, root: Path) -> bool:
    try:
        rel_parts = path.relative_to(root).parts
    except Exception:
        rel_parts = path.parts
    return any(part in SKIP_DIRS for part in rel_parts)


def language_for(path: Path) -> str:
    ext = path.suffix.lower()
    return {
        ".py": "Python",
        ".js": "JavaScript",
        ".jsx": "JavaScript",
        ".ts": "TypeScript",
        ".tsx": "TypeScript",
        ".mjs": "JavaScript",
        ".cjs": "JavaScript",
        ".java": "Java",
        ".go": "Go",
        ".rs": "Rust",
        ".rb": "Ruby",
        ".php": "PHP",
        ".vue": "Vue",
        ".svelte": "Svelte",
        ".c": "C",
        ".h": "C/C++ Header",
        ".cpp": "C++",
        ".cc": "C++",
        ".cxx": "C++",
        ".hpp": "C++ Header",
        ".hh": "C++ Header",
        ".hxx": "C++ Header",
        ".cs": "C#",
        ".swift": "Swift",
        ".html": "HTML",
        ".htm": "HTML",
        ".xhtml": "HTML",
        ".sh": "Shell",
        ".bash": "Shell",
        ".zsh": "Shell",
        ".md": "Markdown",
        ".markdown": "Markdown",
        ".mdx": "Markdown",
        ".txt": "Text",
    }.get(ext, "Other")


def read_text(path: Path) -> str | None:
    try:
        if path.stat().st_size > MAX_READ_BYTES:
            return None
        return path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return None


def iter_candidate_files(root: Path) -> Iterable[Path]:
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if is_skipped(path, root):
            continue
        if path.suffix.lower() in CODE_EXTS or path.suffix.lower() in MARKDOWN_EXTS:
            yield path


def extract_python_functions_and_imports(text: str) -> tuple[list[str], list[str]]:
    functions: list[str] = []
    imports: list[str] = []
    try:
        tree = ast.parse(text)
    except Exception:
        return functions, imports

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            functions.append(node.name)
        elif isinstance(node, ast.Import):
            imports.extend(alias.name for alias in node.names if alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.append("." * node.level + node.module)
            elif node.level:
                imports.append("." * node.level)
    return sorted(set(functions)), sorted(set(imports))


def extract_generic_functions_and_imports(text: str) -> tuple[list[str], list[str]]:
    imports: list[str] = []
    functions: list[str] = []

    for m in IMPORT_RE.finditer(text):
        imp = m.group("imp1") or m.group("imp2") or m.group("imp3") or m.group("imp4")
        if imp:
            imports.append(imp.strip())

    for m in FUNC_RE.finditer(text):
        name = (
            m.group("jsfunc")
            or m.group("arrow")
            or m.group("class")
            or m.group("gofunc")
            or m.group("rustfunc")
        )
        if name:
            functions.append(name)

    return sorted(set(functions)), sorted(set(imports))


def candidate_paths_for_import(root: Path, src_rel: str, imp: str, all_paths: set[str]) -> list[str]:
    # External package: keep unresolved unless it resolves to an internal workspace-ish path.
    candidates: list[str] = []
    src_dir = Path(src_rel).parent

    def add_file_variants(base: Path) -> None:
        stem = str(base).replace("\\", "/").lstrip("./")
        for ext in [".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".json", ".vue", ".svelte"]:
            candidates.append(stem + ext)
        for idx in [
            "index.py", "__init__.py", "index.js", "index.jsx", "index.ts",
            "index.tsx", "index.mjs", "index.cjs",
        ]:
            candidates.append((base / idx).as_posix().lstrip("./"))

    if imp.startswith("."):
        add_file_variants(src_dir / imp)
    elif imp.startswith("@/"):
        # Common TS alias. Try repo root.
        add_file_variants(Path(imp[2:]))
        add_file_variants(Path("src") / imp[2:])
        add_file_variants(Path("apps/web") / imp[2:])
    elif imp.startswith("src/") or imp.startswith("apps/") or imp.startswith("packages/"):
        add_file_variants(Path(imp))
    else:
        # Package import; workspace resolver can be added later.
        return []

    found = []
    for c in candidates:
        norm = Path(c).as_posix().replace("//", "/")
        if norm in all_paths:
            found.append(norm)
    return sorted(set(found))


def security_candidates(path: str, text: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    lines = text.splitlines()
    for name, rx in SECRET_PATTERNS + SECURITY_PATTERNS:
        for i, line in enumerate(lines, 1):
            if rx.search(line):
                rows.append({
                    "kind": name,
                    "line": i,
                    "severity": "HIGH" if name in {"PRIVATE_KEY", "OPENAI_KEY", "AWS_ACCESS_KEY"} else "REVIEW",
                    "sample": line.strip()[:220],
                })
                break
    return rows


def pattern_candidates(path: str, text: str, functions: list[str], fan_out: int) -> tuple[list[str], list[str]]:
    patterns: list[str] = []
    anti: list[str] = []
    lower = text.lower()
    loc = len(text.splitlines())

    if re.search(r"\bgetInstance\s*\(|\binstance\s*=", text):
        patterns.append("SINGLETON_CANDIDATE")
    if re.search(r"\bcreate[A-Z]\w*\s*\(|\bfactory\b", text):
        patterns.append("FACTORY_CANDIDATE")
    if re.search(r"\b(on|emit|dispatch|subscribe|listener|observer)\b", lower):
        patterns.append("OBSERVER_EVENT_CANDIDATE")
    if path.endswith((".tsx", ".jsx", ".ts", ".js")) and re.search(r"\buse[A-Z]\w+\s*\(", text):
        patterns.append("REACT_HOOK_CANDIDATE")

    if loc >= 500:
        anti.append("LARGE_FILE_CANDIDATE")
    if len(functions) >= 25:
        anti.append("MANY_FUNCTIONS_CANDIDATE")
    if fan_out >= 15:
        anti.append("HIGH_COUPLING_CANDIDATE")
    if re.search(r"\bTODO\b|\bFIXME\b|\bHACK\b", text):
        anti.append("TECH_DEBT_MARKER")

    return sorted(set(patterns)), sorted(set(anti))


def markdown_links(root: Path, path: Path, text: str, all_paths: set[str]) -> list[dict[str, str]]:
    rel = path.relative_to(root).as_posix()
    out: list[dict[str, str]] = []

    for m in WIKI_RE.finditer(text):
        target = m.group(1).strip()
        candidates = [
            target,
            target + ".md",
            target.replace(" ", "%20") + ".md",
        ]
        resolved = ""
        for c in candidates:
            matches = [p for p in all_paths if p.endswith(c)]
            if matches:
                resolved = sorted(matches)[0]
                break
        out.append({"source": rel, "target": target, "resolved": resolved, "kind": "wiki"})

    for m in MD_LINK_RE.finditer(text):
        target = m.group(1).split("#", 1)[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        base = (Path(rel).parent / target).as_posix()
        resolved = base if base in all_paths else ""
        out.append({"source": rel, "target": target, "resolved": resolved, "kind": "markdown"})
    return out


def reverse_reachable(start: str, reverse_edges: dict[str, set[str]]) -> set[str]:
    seen: set[str] = set()
    q: deque[str] = deque([start])
    while q:
        node = q.popleft()
        for parent in reverse_edges.get(node, set()):
            if parent not in seen:
                seen.add(parent)
                q.append(parent)
    return seen


def build_profile(root_arg: str | Path) -> dict[str, Any]:
    root = Path(root_arg).expanduser().resolve()
    files = sorted(iter_candidate_files(root), key=lambda p: p.relative_to(root).as_posix())
    all_paths = {p.relative_to(root).as_posix() for p in files}

    profiles: dict[str, FileProfile] = {}
    raw_texts: dict[str, str] = {}
    md_edges: list[dict[str, str]] = []

    for path in files:
        rel = path.relative_to(root).as_posix()
        text = read_text(path)
        if text is None:
            continue
        raw_texts[rel] = text

        lang = language_for(path)
        if path.suffix.lower() == ".py":
            functions, imports = extract_python_functions_and_imports(text)
        else:
            functions, imports = extract_generic_functions_and_imports(text)

        resolved: list[str] = []
        unresolved: list[str] = []
        for imp in imports:
            hits = candidate_paths_for_import(root, rel, imp, all_paths)
            if hits:
                resolved.extend(hits)
            else:
                unresolved.append(imp)

        profiles[rel] = FileProfile(
            path=rel,
            language=lang,
            size_bytes=path.stat().st_size,
            loc=len(text.splitlines()),
            functions=functions,
            imports=sorted(set(imports)),
            resolved_dependencies=sorted(set(resolved)),
            unresolved_imports=sorted(set(unresolved)),
            security_candidates=security_candidates(rel, text),
            pattern_candidates=[],
            anti_pattern_candidates=[],
        )

        if path.suffix.lower() in MARKDOWN_EXTS:
            md_edges.extend(markdown_links(root, path, text, all_paths))

    reverse_edges: dict[str, set[str]] = defaultdict(set)
    forward_edges: dict[str, set[str]] = defaultdict(set)

    for rel, prof in profiles.items():
        for dep in prof.resolved_dependencies:
            if dep in profiles:
                forward_edges[rel].add(dep)
                reverse_edges[dep].add(rel)

    for rel, prof in profiles.items():
        prof.fan_out = len(forward_edges.get(rel, set()))
        prof.fan_in = len(reverse_edges.get(rel, set()))

    # Recalculate anti-patterns after fan_out known.
    for rel, prof in profiles.items():
        pats, anti = pattern_candidates(rel, raw_texts.get(rel, ""), prof.functions, prof.fan_out)
        prof.pattern_candidates = pats
        prof.anti_pattern_candidates = anti

    for rel, prof in profiles.items():
        prof.blast_radius_count = len(reverse_reachable(rel, reverse_edges))

    circular = detect_cycles(forward_edges)
    duplicate_candidates = detect_duplicate_code(raw_texts)
    health = compute_health(profiles, circular, duplicate_candidates)

    return {
        "version": VERSION,
        "role": "DERIVATIVE_REPO_MAP",
        "root": str(root),
        "repo_sha256_manifest": manifest_hash(profiles),
        "summary": {
            "files_profiled": len(profiles),
            "dependency_edges": sum(len(v) for v in forward_edges.values()),
            "markdown_edges": len(md_edges),
            "security_candidates": sum(len(p.security_candidates) for p in profiles.values()),
            "pattern_candidates": sum(len(p.pattern_candidates) for p in profiles.values()),
            "anti_pattern_candidates": sum(len(p.anti_pattern_candidates) for p in profiles.values()),
            "circular_dependency_candidates": len(circular),
            "duplicate_code_candidates": len(duplicate_candidates),
        },
        "health": health,
        "files": [asdict(p) for p in profiles.values()],
        "dependencies": [
            {"source": src, "target": dst}
            for src, targets in sorted(forward_edges.items())
            for dst in sorted(targets)
        ],
        "reverse_dependencies": [
            {"target": target, "dependent": dep}
            for target, deps in sorted(reverse_edges.items())
            for dep in sorted(deps)
        ],
        "markdown_links": md_edges,
        "circular_dependencies": circular,
        "duplicate_code_candidates": duplicate_candidates,
        "patch_risk": patch_risk_rows(profiles),
        "ai_use_contract": [
            "This is a derivative repo map, not source code.",
            "Verify source files before making code claims.",
            "Security findings are candidates, not proven vulnerabilities.",
            "Blast radius is dependency-graph based and may undercount dynamic imports.",
            "Remote repo analysis must preserve commit hash before being treated as stable.",
        ],
    }


def manifest_hash(profiles: dict[str, FileProfile]) -> str:
    h = hashlib.sha256()
    for rel in sorted(profiles):
        p = profiles[rel]
        h.update(rel.encode())
        h.update(str(p.size_bytes).encode())
        h.update(str(p.loc).encode())
        h.update(",".join(p.resolved_dependencies).encode())
    return h.hexdigest()


def detect_cycles(forward_edges: dict[str, set[str]], limit: int = 100) -> list[list[str]]:
    cycles: list[list[str]] = []
    seen: set[tuple[str, ...]] = set()

    def dfs(node: str, path: list[str], visiting: set[str]) -> None:
        if len(cycles) >= limit:
            return
        for nxt in forward_edges.get(node, set()):
            if nxt in path:
                cyc = path[path.index(nxt):] + [nxt]
                key = tuple(cyc)
                if key not in seen:
                    seen.add(key)
                    cycles.append(cyc)
                continue
            if nxt in visiting:
                continue
            dfs(nxt, path + [nxt], visiting | {nxt})

    for node in sorted(forward_edges):
        dfs(node, [node], {node})
        if len(cycles) >= limit:
            break
    return cycles


def normalize_for_duplicate(text: str) -> str:
    lines = []
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith(("#", "//", "/*", "*")):
            continue
        lines.append(re.sub(r"\s+", " ", s))
    return "\n".join(lines)


def detect_duplicate_code(raw_texts: dict[str, str], limit: int = 80) -> list[dict[str, Any]]:
    blocks: dict[str, list[str]] = defaultdict(list)
    for rel, text in raw_texts.items():
        norm = normalize_for_duplicate(text)
        if len(norm) < 600:
            continue
        # Coarse chunks; candidate only.
        words = norm.split()
        for i in range(0, max(0, len(words) - 80), 80):
            chunk = " ".join(words[i:i+80])
            digest = hashlib.sha1(chunk.encode()).hexdigest()
            blocks[digest].append(rel)

    out = []
    for digest, paths in blocks.items():
        unique = sorted(set(paths))
        if len(unique) >= 2:
            out.append({"hash": digest, "files": unique[:8], "file_count": len(unique)})
        if len(out) >= limit:
            break
    return out


def compute_health(
    profiles: dict[str, FileProfile],
    cycles: list[list[str]],
    duplicate_candidates: list[dict[str, Any]],
) -> dict[str, Any]:
    n = max(1, len(profiles))
    security = sum(len(p.security_candidates) for p in profiles.values())
    high_coupling = sum(1 for p in profiles.values() if "HIGH_COUPLING_CANDIDATE" in p.anti_pattern_candidates)
    large_files = sum(1 for p in profiles.values() if "LARGE_FILE_CANDIDATE" in p.anti_pattern_candidates)

    score = 100.0
    score -= min(35, security * 4)
    score -= min(20, len(cycles) * 3)
    score -= min(15, high_coupling * 1.5)
    score -= min(10, large_files * 1.0)
    score -= min(10, len(duplicate_candidates) * 0.8)
    score = max(0.0, round(score, 1))

    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    return {
        "score": score,
        "grade": grade,
        "components": {
            "files": n,
            "security_candidates": security,
            "circular_dependency_candidates": len(cycles),
            "high_coupling_files": high_coupling,
            "large_files": large_files,
            "duplicate_code_candidates": len(duplicate_candidates),
        },
        "classification": "navigation_health_score_candidate",
    }


def patch_risk_rows(profiles: dict[str, FileProfile]) -> list[dict[str, Any]]:
    rows = []
    for p in profiles.values():
        risk = (
            p.blast_radius_count * 3
            + p.fan_in * 2
            + p.fan_out
            + len(p.security_candidates) * 5
            + len(p.anti_pattern_candidates) * 2
        )
        if risk >= 50:
            level = "HIGH"
        elif risk >= 20:
            level = "MEDIUM"
        else:
            level = "LOW"
        rows.append({
            "path": p.path,
            "risk_score": risk,
            "risk_level": level,
            "blast_radius_count": p.blast_radius_count,
            "fan_in": p.fan_in,
            "fan_out": p.fan_out,
            "security_candidates": len(p.security_candidates),
            "anti_pattern_candidates": ",".join(p.anti_pattern_candidates),
        })
    return sorted(rows, key=lambda r: (-r["risk_score"], r["path"]))


def write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for row in rows:
            w.writerow({k: row.get(k, "") for k in fields})


def write_outputs(profile: dict[str, Any], out_dir: str | Path) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    (out / "repo_code_profile.json").write_text(
        json.dumps(profile, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    files = profile["files"]

    write_csv(
        out / "reverse_dependencies.csv",
        profile["reverse_dependencies"],
        ["target", "dependent"],
    )
    write_csv(
        out / "blast_radius.csv",
        profile["patch_risk"],
        [
            "path", "risk_score", "risk_level", "blast_radius_count",
            "fan_in", "fan_out", "security_candidates", "anti_pattern_candidates",
        ],
    )
    write_csv(
        out / "markdown_links.csv",
        profile["markdown_links"],
        ["source", "target", "resolved", "kind"],
    )

    sec_rows = []
    for p in files:
        for issue in p.get("security_candidates", []):
            sec_rows.append({
                "path": p["path"],
                "kind": issue.get("kind"),
                "line": issue.get("line"),
                "severity": issue.get("severity"),
                "sample": issue.get("sample"),
            })
    write_csv(
        out / "security_candidates.csv",
        sec_rows,
        ["path", "kind", "line", "severity", "sample"],
    )

    pattern_rows = []
    for p in files:
        for item in p.get("pattern_candidates", []):
            pattern_rows.append({"path": p["path"], "kind": item, "type": "pattern"})
        for item in p.get("anti_pattern_candidates", []):
            pattern_rows.append({"path": p["path"], "kind": item, "type": "anti_pattern"})
    write_csv(
        out / "code_pattern_candidates.csv",
        pattern_rows,
        ["path", "kind", "type"],
    )

    write_markdown_report(profile, out / "repo_architecture_report.md")


def write_markdown_report(profile: dict[str, Any], path: Path) -> None:
    s = profile["summary"]
    h = profile["health"]
    top_risk = profile["patch_risk"][:20]

    lines = [
        "# asx-read Repo Architecture Report",
        "",
        f"version: `{profile['version']}`",
        f"role: `{profile['role']}`",
        f"root: `{profile['root']}`",
        f"manifest_hash: `{profile['repo_sha256_manifest']}`",
        "",
        "## Summary",
        "",
        f"- files_profiled: {s['files_profiled']}",
        f"- dependency_edges: {s['dependency_edges']}",
        f"- markdown_edges: {s['markdown_edges']}",
        f"- security_candidates: {s['security_candidates']}",
        f"- pattern_candidates: {s['pattern_candidates']}",
        f"- anti_pattern_candidates: {s['anti_pattern_candidates']}",
        f"- circular_dependency_candidates: {s['circular_dependency_candidates']}",
        f"- duplicate_code_candidates: {s['duplicate_code_candidates']}",
        "",
        "## Health Candidate",
        "",
        f"- grade: {h['grade']}",
        f"- score: {h['score']}",
        "- classification: navigation_health_score_candidate",
        "",
        "## Top Patch-Risk Files",
        "",
        "| Risk | Level | File | Blast radius | fan_in | fan_out |",
        "|---:|---|---|---:|---:|---:|",
    ]

    for r in top_risk:
        lines.append(
            f"| {r['risk_score']} | {r['risk_level']} | `{r['path']}` | "
            f"{r['blast_radius_count']} | {r['fan_in']} | {r['fan_out']} |"
        )

    lines += [
        "",
        "## AI Use Contract",
        "",
    ]
    lines.extend(f"- {x}" for x in profile["ai_use_contract"])
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def run_code_profile(repo_dir: str | Path, out_dir: str | Path) -> dict[str, Any]:
    profile = build_profile(repo_dir)
    write_outputs(profile, out_dir)
    return profile


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("repo_dir")
    ap.add_argument("-o", "--out-dir", required=True)
    ns = ap.parse_args()
    prof = run_code_profile(ns.repo_dir, ns.out_dir)
    print(json.dumps(prof["summary"], indent=2))
