# ASX Comp

The ChatGPT FTools record describes a compression utility for supported formats. Its PDF lane includes specialized text-oriented and high-compression modes; the tool is intended to remain separate from conversion and merging.

## Usage and source status

```sh
./asx-comp --help
./asx-comp -s 3 FILE.pdf
./asx-comp -t FILE.pdf
```

The recovered Bash script routes files to format-specific compression paths, with low/medium/high levels and a PDF text-only option. It writes outputs under `asx-comp-sub/`. The source is a snapshot from the FTools merged PDF; it has not been installed or runtime-tested here. Later conversation history discusses more specialized flags, but they are not present in this recovered script body.
