# ASX Merge

The recovered Bash merge script combines multiple inputs of a selected supported format. It supports recursive folder collection, exclusions, and a dedicated `asx-merge-sub/` output folder; `asx-join` is the historical join alias under its ASX name. Its `-d` option can delete rejected empty or bad inputs. The separate filename-navigation feature can decorate a merged PDF with source titles, a table of contents, source page ranges, and optional text excerpts.

## Included files

- `asx-merge-filenames.py`: recovered filename-navigation implementation.
- `asx-merge`: script snapshot recovered from `chatgpt-fmerge.txt`.

The merge script is a historical transcript snapshot, not a verified current release. The filename-navigation installer and its machine-specific tests are omitted because they patch or depend on multiple system-wide FMerge paths, including a user-specific implementation path. The feature flags use the `ASX_MERGE_` prefix, but integration with this recovered merge snapshot has not been established. Review and back up inputs before using `-d`.
