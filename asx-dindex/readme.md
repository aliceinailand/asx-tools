# ASX Directory Index

The ChatGPT records describe `fdindex` as a directory indexer, separate from `findex`'s per-file metadata and PDF coverage report. The exact index schema and recursion/filter options are not established by the reviewed source artifacts.

## Usage and source status

```sh
./asx-dindex DIRECTORY
./asx-dindex -r DIRECTORY
```

The recovered Bash script indexes a directory tree and supports recursive and delete-rejected-file options. It is a snapshot from `ftools_fmerge_merged.pdf` and has not been installed or runtime-tested here. The `-d` option can delete empty, broken, or mismatched supported files; review the code and make backups before using it.
