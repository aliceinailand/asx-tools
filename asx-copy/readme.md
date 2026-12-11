# ASX Copy

The ChatGPT records describe `fcopy` as copying selected files to a destination, with list-only and dry-run options. Selection filters are shared with `flist`; existing destination files are skipped.

## Source status

The `asx-copy` wrapper calls the shared `asx-file-ops` implementation in the sibling folder. The two must be installed together. Bash syntax passed; no behavioral run was performed.
