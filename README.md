# ASX Tools

Focused, single-purpose file utilities for Alison Scorpion (ASX). Each tool has its own directory and `readme.md`.

## Source and release status

The reviewed source lane for this collection was `AI_DATA/ChatGPT`, including the `ftools` inventory captured in `chatgpt-fmath.txt~`. That inventory names 34 tools. This repository has a folder and `readme.md` for every named tool, plus additional tools found in the ChatGPT records (including the file-operations entry points and the separate open/close histories). Each folder states whether executable source was recovered. Transcript scripts are historical snapshots, not claims about the latest installed versions; design notes and patch fragments are not presented as complete current executables.

Recovered executable snapshots are published in [`asx-index`](asx-index/), [`asx-dtree`](asx-dtree/), [`asx-dindex`](asx-dindex/), [`asx-seek`](asx-seek/), [`asx-dedupe`](asx-dedupe/), [`asx-delete`](asx-delete/), [`asx-comp`](asx-comp/), [`asx-conv`](asx-conv/), [`asx-diff`](asx-diff/), [`asx-web`](asx-web/), [`asx-read`](asx-read/), [`asx-merge`](asx-merge/), [`asx-gdrive`](asx-gdrive/), [`asx-aszm`](asx-aszm/), [`asx-ocr`](asx-ocr/), [`asx-visual`](asx-visual/), [`asx-term`](asx-term/), [`asx-ops`](asx-ops/), and [`asx-email`](asx-email/). The file-operations tool is shared by [`asx-file-ops`](asx-file-ops/) and the separate [`asx-list`](asx-list/), [`asx-move`](asx-move/), and [`asx-copy`](asx-copy/) entry points. The merge folder also contains filename-navigation code. Historical machine-specific installers and tests are excluded. No installer was run.

## Tool inventory

| Tool | Purpose | Source status |
|---|---|---|
| [asx-aszm](asx-aszm/readme.md) | Combine index, OCR, and visual reports into a basic file-classification summary | Standalone script available |
| [asx-audio](asx-audio/readme.md) | Extract or convert audio streams, distinct from speech transcription | Inventory and role history only |
| [asx-chain](asx-chain/readme.md) | Trace tool relationships and data flow | Mentioned; implementation not found |
| [asx-chunk](asx-chunk/readme.md) | Split supported input into size-bounded chunks | Design and patch history; no complete script |
| [asx-comp](asx-comp/readme.md) | Compress files, including specialized PDF modes | Transcript script available |
| [asx-conv](asx-conv/readme.md) | Convert between supported file formats | Transcript script available |
| [asx-copy](asx-copy/readme.md) | Copy selected files using shared filters; skips existing targets | Entry point and shared implementation available |
| [asx-dedupe](asx-dedupe/readme.md) | Find duplicate files and report, quarantine, or permanently remove copies | Transcript script available |
| [asx-delete](asx-delete/readme.md) | Quarantine selected or empty files | Transcript script available |
| [asx-diff](asx-diff/readme.md) | Compare files or web snapshots and report content changes | Transcript script available |
| [asx-dindex](asx-dindex/readme.md) | Build a directory-oriented index | Transcript script available |
| [asx-drive](asx-drive/readme.md) | Local-disk status/count/report/tree/cleanup/open workflows | Later installer source flattened in transcript; no reliable standalone script |
| [asx-dtree](asx-dtree/readme.md) | Produce a tree map with per-file summary cards | Transcript script available |
| [asx-edup](asx-edup/readme.md) | Historical typo-safe entry point that forwards to ASX Dedupe | Alias wrapper available |
| [asx-email](asx-email/readme.md) | Search local Maildir by date/header/body and export matching messages as `.eml` | Historical standalone snapshot; later progress and matching patches not integrated |
| [asx-extract](asx-extract/readme.md) | Deterministically extract text, images, metadata, attachments, or audio; transcript requests route to ASX Scribe | Design/history only |
| [asx-file-ops](asx-file-ops/readme.md) | Shared implementation for list, move, and copy file selection and operations | Transcript script available |
| [asx-gdrive](asx-gdrive/readme.md) | Google Drive/rclone mount, transfer, count, ID, and duplicate workflows | Complete historical script snapshot; later cleanup/share/open patches not integrated |
| [asx-index](asx-index/readme.md) | File metadata and PDF text/image coverage report | Script available |
| [asx-indexmath](asx-indexmath/readme.md) | Index metrics/calculation utility | PDF extraction damaged Python indentation; no runnable source |
| [asx-indexrefs](asx-indexrefs/readme.md) | Resolve references between indexed files | Inventory only |
| [asx-list](asx-list/readme.md) | Select and list files and print a match count | Entry point and shared implementation available |
| [asx-log](asx-log/readme.md) | Inspect or manage tool activity logs | Inventory only |
| [asx-map](asx-map/readme.md) | Create, inspect, or verify file maps and relationships | Mentioned; implementation not found |
| [asx-merge](asx-merge/readme.md) | Merge files; includes filename navigation and historical `asx-join` alias | Transcript script and feature source available |
| [asx-move](asx-move/readme.md) | Move selected files using shared filters; skips existing targets | Entry point and shared implementation available |
| [asx-ocr](asx-ocr/readme.md) | OCR PDF pages and images; emits text and per-page CSV summaries | Standalone script available |
| [asx-ops](asx-ops/readme.md) | Dispatch to separate ASX commands and common file-operation shortcuts | Transcript script available |
| [asx-parts](asx-parts/readme.md) | Divide input into a requested number of parts | Design/history only |
| [asx-patterns](asx-patterns/readme.md) | Discover recurring lexical, structural, relational, and other patterns | Design/history only |
| [asx-read](asx-read/readme.md) | Read local files, extract text/metadata, and emit retrieval records; includes a codebase profiler | Transcript command and helper available |
| [asx-record](asx-record/readme.md) | Voice/audio capture in later role notes; structured activity/evidence metadata in the inventory | Conflicting role descriptions; no source |
| [asx-scribe](asx-scribe/readme.md) | Speech-to-text transcription for audio/video, split from legacy ASX Text behavior | Role history only |
| [asx-seek](asx-seek/readme.md) | Search filenames/content and report duplicate files | Transcript script available |
| [asx-split](asx-split/readme.md) | Split supported documents by page or configured unit | Design/history and patch fragments; no complete script |
| [asx-term](asx-term/readme.md) | Manage a tmux terminal session, logs, scrollback capture, and clipboard output | Transcript script available |
| [asx-text](asx-text/readme.md) | Intended text transformations; older notes say it was used for media transcription before the proposed migration to ASX Scribe | Role history only |
| [asx-verify](asx-verify/readme.md) | Verify indexed sources and processing receipts | Mentioned; implementation not found |
| [asx-visual](asx-visual/readme.md) | Report PDF page text/image counts and image dimensions | Standalone script available |
| [asx-web](asx-web/readme.md) | Retrieve pages and site maps with provenance metadata | Transcript script available |
| [asx-open](asx-open/readme.md) | Open files/folders or manage opening/default programs | Described behavior; complete script source not recovered |
| [asx-close](asx-close/readme.md) | Close opened files or manage their default application | Mentioned; distinct behavior unresolved |

Names use the `asx-` prefix in place of the historical `f` prefix. This is an inventory and source-recovery snapshot, not a claim that every documented tool is runnable or release-tested.

## Identity

Prepared by Codex, an OpenAI ChatGPT model, operating from the Alison Scorpion Codex lane at `agents/codex/`.
