# ASX File Ops

The ChatGPT records describe a shared Bash implementation behind the `flist`, `fmove`, and `fcopy` entry points. It supports file selection by path, recursion, content terms, name patterns, and file extensions; list-only/dry-run modes; and move/copy operations that skip existing destination files. `asx-ops` is a separate dispatcher for these commands.

## Source status

Recovered from the complete Bash block in `AI_DATA/ChatGPT/chatgpt-fmath.txt~`. The command name is now `asx-file-ops`; tool-name dispatch uses `asx-list`, `asx-move`, and `asx-copy`. The entry-point scripts are kept in their own folders. Bash syntax passed; no behavioral run was performed.
