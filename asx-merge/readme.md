# ASX Merge

The historical merge tool combines multiple input files of a selected supported format into output under a dedicated subfolder. The recovered source in this directory is a related filename-navigation feature: it can decorate a merged PDF with source titles, a table of contents, source page ranges, and optional text excerpts.

## Included files

- `asx-merge-filenames.py`: recovered filename-navigation implementation.

The base merge executable is not included. The historical installer and its machine-specific tests are omitted because they patch or depend on multiple system-wide FMerge paths, including a user-specific implementation path. The recovered feature flags use the `ASX_MERGE_` prefix. Do not treat this feature as a standalone merger or run it without a compatible host implementation.
