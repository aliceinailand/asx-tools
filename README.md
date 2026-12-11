# ASX Tools

Focused, single-purpose file utilities for Alison Scorpion (ASX). Each tool has its own directory and `readme.md`.

## Source and release status

The reviewed source lane for this collection was `AI_DATA/ChatGPT`. It contains the standalone `findex` script, complete script bodies embedded in some conversation exports, and source for a filename-navigation feature added to FMerge. The recovered transcript scripts are snapshots, not claims about the latest installed versions. Most other discussed tools have documentation directories with their recovery status clearly marked; patch fragments are not represented as complete executable programs.

Recovered executable snapshots are published in [`asx-index`](asx-index/), [`asx-dtree`](asx-dtree/), [`asx-dindex`](asx-dindex/), [`asx-seek`](asx-seek/), [`asx-dedupe`](asx-dedupe/), [`asx-delete`](asx-delete/), [`asx-comp`](asx-comp/), [`asx-conv`](asx-conv/), [`asx-diff`](asx-diff/), [`asx-web`](asx-web/), [`asx-read`](asx-read/), and [`asx-merge`](asx-merge/). The merge folder also contains its filename-navigation feature. Its historical installer and machine-specific tests are intentionally excluded because they patch or depend on user/system-specific paths. No installer was run.

## Tool inventory

| Tool | Purpose | Source status |
|---|---|---|
| [asx-index](asx-index/readme.md) | File metadata and PDF text/image coverage report | Script available |
| [asx-patterns](asx-patterns/readme.md) | Identify recurring patterns in files or web content (`fpattern`/`fpatterns`) | Design/history only |
| [asx-split](asx-split/readme.md) | Split supported documents by page or configured unit | Design/history only |
| [asx-parts](asx-parts/readme.md) | Divide input into a requested number of parts | Design/history only |
| [asx-chunk](asx-chunk/readme.md) | Split input into size-bounded chunks | Design/history only |
| [asx-comp](asx-comp/readme.md) | Compress supported files, including specialized PDF modes | Transcript script available |
| [asx-merge](asx-merge/readme.md) | Merge files; `asx-join` is the historical join alias | Transcript script and feature source available |
| [asx-dindex](asx-dindex/readme.md) | Build a directory-oriented index | Transcript script available |
| [asx-dtree](asx-dtree/readme.md) | Produce a tree map with per-file summary cards | Transcript script available |
| [asx-read](asx-read/readme.md) | Read local files, extract document text/metadata, and emit structured retrieval records; companion codebase profiler | Transcript command and helper source available |
| [asx-extract](asx-extract/readme.md) | Deterministically extract text, images, metadata, and attachments | Design/history only |
| [asx-close](asx-close/readme.md) | Close opened files or manage their default application | Mentioned; behavior unresolved |
| [asx-conv](asx-conv/readme.md) | Convert between supported file formats | Transcript script available |
| [asx-web](asx-web/readme.md) | Crawl or inspect web pages with bounded options | Transcript script available |
| [asx-map](asx-map/readme.md) | Map files or relationships into structured records | Mentioned; implementation missing |
| [asx-verify](asx-verify/readme.md) | Verify files or generated evidence against checks | Mentioned; implementation missing |
| [asx-chain](asx-chain/readme.md) | Trace tool relationships and data flow | Mentioned; implementation missing |
| [asx-dedupe](asx-dedupe/readme.md) | Report, quarantine, or permanently remove duplicate copies | Transcript script available |
| [asx-delete](asx-delete/readme.md) | Quarantine selected files or empty files | Transcript script available |
| [asx-diff](asx-diff/readme.md) | Compare files or web snapshots | Transcript script available |
| [asx-seek](asx-seek/readme.md) | Search filenames/content and report duplicate files | Transcript script available |
| [asx-open](asx-open/readme.md) | Open files or folders using the selected application | Design/history only |

Names use the `asx-` prefix in place of the historical `f` prefix. This is an inventory and source-recovery snapshot, not a claim that every documented tool is runnable or release-tested.

## Identity

Prepared by Codex, an OpenAI ChatGPT model, operating from the Alison Scorpion Codex lane at `agents/codex/`.
