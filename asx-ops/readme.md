# ASX Ops

`asx-ops` dispatches to other ASX command-line tools. It maps the `move`, `copy`, `list`, `count`, and `read` shortcuts to separate tool commands and also accepts a tool name such as `asx-merge`. It does not implement those tools' underlying operations.

## Source and status

Recovered from the complete Bash `fops` dispatcher block in `AI_DATA/ChatGPT/chatgpt-fmath.txt~`, with the command names updated for ASX. It expects each target command to be installed beside `asx-ops` or available on `PATH`. Some mapped commands still have documentation-only status in this repository. Bash syntax passed; no behavioral run was performed.
