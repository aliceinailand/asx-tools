# ASX Delete

`asx-delete` moves selected files, directories, or zero-byte files into a dated quarantine folder under `~/Deletion` and writes a manifest. Its recovered implementation does not permanently delete the selected targets.

The Bash script comes from `chatgpt-fseek.txt`. It has had a shell syntax check only; file-move behavior was not exercised.
