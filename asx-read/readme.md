# ASX Read

`asx-read` is the recovered FRead retrieval-layer command. It inventories and reads supported local files, extracts text and metadata from common document formats, and can emit structured records for downstream indexing and review. The companion `asx-read-repo-code-profile.py` creates a codebase profile with dependency relationships and architecture summaries; it is a separate helper, not the retrieval engine.

## Source and verification status

The main command was recovered from the complete `FREAD_EOF` source block in `AI_DATA/ChatGPT/Fread Retrieval Layer.md`. The companion helper was recovered from `chatgpt-fread.txt`. Both are historical transcript snapshots. The main command passed Python syntax parsing; the helper also passed syntax parsing. Behavioral operation has not been run as part of this recovery.

The source describes format-specific extraction and metadata. Results depend on available system utilities and optional Python packages; inspect the command's help and source before relying on a particular format path. This tool reads local input files and writes reports/output files as directed by its options.
