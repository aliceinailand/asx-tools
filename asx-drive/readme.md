# ASX Drive

`asx-drive` is the Google Drive and `rclone` operations layer. This recovered historical snapshot provides mount/unmount/status and size commands, file and folder copy, a deprecated clone alias, duplicate reporting, guarded deduplication, count, and Drive ID lookup. It is distinct from local file indexing and local duplicate tools.

## Source status

The executable is the complete standalone script snapshot from `AI_DATA/ChatGPT/chatgpt-google-drive-file-index.txt`, with the command and environment-variable names updated for ASX. Later `clean`, `share`, and `open` features occur in patch instructions and are not included in this snapshot. It requires a configured `rclone` remote; no credentials or account configuration are included. The script passed `bash -n`; no Drive operations were run.
