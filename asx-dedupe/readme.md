# ASX Dedupe

`asx-dedupe` compares file contents through `fdupes`. Its default mode reports duplicate groups, `-names` reports same-name collisions, `-q=PATH` quarantines copies after the first item in each group, and `-permaremove` permanently removes those copies. `--dry-run` previews actions.

## Source status

The recovered Bash script is from `chatgpt-fseek.txt` and has had a shell syntax check only. Permanent removal is implemented in the published source; review the code, verify the selected root, and use dry-run first. No runtime test is claimed.
