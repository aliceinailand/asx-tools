# ASX Term

`asx-term` manages a named `tmux` session for agent or long-running terminal work. It can start or attach to the session, create windows, send commands in the `codex` and `grok` windows, capture scrollback, inspect recent logs, follow the active log, and copy a cleaned capture to the clipboard. Session output and captures are stored under `~/terminal_reports` by default; `ASX_TERM_REPORTS` overrides that directory.

## Source and behavior notes

Recovered from the standalone `fterm` block in `AI_DATA/ChatGPT/chatgpt-google-drive-file-index.txt` and renamed for ASX. Requires `tmux`; clipboard copying uses `xclip` or `xsel`. It records terminal output via tmux pipe-pane and captures visible scrollback, not raw keyboard input. Bash syntax passed; no behavioral run was performed.
