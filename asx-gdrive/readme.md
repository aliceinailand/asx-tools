# ASX GDrive

`asx-gdrive` is the Google Drive and `rclone` workflow tool. This recovered historical snapshot provides mount/unmount/status and size commands, file and folder copy, a deprecated clone alias, duplicate reporting, guarded deduplication, count, and Drive ID lookup. Later notes distinguish these cloud operations from the local-disk `asx-drive` lane.

## Source and limits

Recovered from a complete standalone Drive script in `AI_DATA/ChatGPT/chatgpt-google-drive-file-index.txt`, with the command and environment-variable names updated for ASX. Later `clean`, `share`, and `open` feature changes occur as patch material and are not integrated here. It requires a configured `rclone` remote; no credentials or account configuration are included. Bash syntax passed; no Drive operations were run.
