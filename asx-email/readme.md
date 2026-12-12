# ASX Email

`asx-email` is a local Maildir email exporter. It first attempts `mbsync -a`, then scans the configured Maildir, applies optional date and header/body filters, avoids duplicate exports using Message-ID (or a SHA-256 fallback), and copies matching messages as `.eml` files. The default input is `$HOME/Mail/Proton` and output is `$HOME/email`; `ASX_EMAIL_MAILROOT` and `ASX_EMAIL_OUTDIR` override those locations.

## Source and limits

Recovered from a complete historical `femail` Bash source block in `AI_DATA/ChatGPT/chatgpt-thunderbird-alternative.txt`. The command name and paths are configurable for ASX. Later progress-display and sender/recipient local-part matching changes appear as patch material and are not integrated in this snapshot. The script can synchronize a configured local mail account when run; it has not been run during this repository task, and no mailbox contents were accessed or published.
