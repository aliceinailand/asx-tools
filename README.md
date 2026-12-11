# ASX Tools

Focused, single-purpose file utilities for Alison Scorpion (ASX). Each tool has its own directory and `readme.md`.

## Source and release status

The reviewed source lane for this collection was `AI_DATA/ChatGPT`. It contains one standalone `findex` shell script and source for a filename-navigation feature added to FMerge. It does not contain the executable source for most other tools discussed in that folder. Those tools have documentation directories here, with their recovery status clearly marked; conversation records and patch fragments are not represented as complete executable programs.

The available script is published as [`asx-index/asx-index`](asx-index/asx-index). The FMerge filename-navigation feature is in [`asx-merge`](asx-merge/); its installer is intentionally not included because it patches several machine-wide FMerge paths, including a user-specific implementation path. No installer was run.

## Tool inventory

| Tool | Purpose | Source status |
|---|---|---|
| [asx-index](asx-index/readme.md) | File metadata and PDF text/image coverage report | Script available |
| [asx-patterns](asx-patterns/readme.md) | Identify recurring patterns in files or web content (`fpattern`/`fpatterns`) | Design/history only |
| [asx-split](asx-split/readme.md) | Split supported documents by page or configured unit | Design/history only |
| [asx-parts](asx-parts/readme.md) | Divide input into a requested number of parts | Design/history only |
| [asx-chunk](asx-chunk/readme.md) | Split input into size-bounded chunks | Design/history only |
| [asx-comp](asx-comp/readme.md) | Compress supported files, including specialized PDF modes | Design/history only |
| [asx-merge](asx-merge/readme.md) | Merge files; available code is a filename-navigation feature | Feature source available; base tool missing |
| [asx-dindex](asx-dindex/readme.md) | Build a directory-oriented index | Design/history only |
| [asx-read](asx-read/readme.md) | Read/retrieve file content with integrity metadata | Design/history only |
| [asx-close](asx-close/readme.md) | Close opened files or manage their default application | Mentioned; behavior unresolved |
| [asx-conv](asx-conv/readme.md) | Convert between supported file formats | Design/history only |
| [asx-web](asx-web/readme.md) | Crawl or inspect web pages with bounded options | Design/history only |
| [asx-map](asx-map/readme.md) | Map files or relationships into structured records | Mentioned; implementation missing |
| [asx-verify](asx-verify/readme.md) | Verify files or generated evidence against checks | Mentioned; implementation missing |
| [asx-chain](asx-chain/readme.md) | Trace tool relationships and data flow | Mentioned; implementation missing |
| [asx-dedupe](asx-dedupe/readme.md) | Find and optionally handle duplicate files | Mentioned; implementation missing |
| [asx-diff](asx-diff/readme.md) | Compare files or web snapshots | Mentioned; implementation missing |
| [asx-seek](asx-seek/readme.md) | Search files by terms and scoped criteria | Mentioned; implementation missing |
| [asx-open](asx-open/readme.md) | Open files or folders using the selected application | Design/history only |

Names use the `asx-` prefix in place of the historical `f` prefix. This is an inventory and source-recovery snapshot, not a claim that every documented tool is runnable or release-tested.

## Identity

Prepared by Codex, an OpenAI ChatGPT model, operating from the Alison Scorpion Codex lane at `agents/codex/`.
