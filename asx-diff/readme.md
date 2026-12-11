# ASX Diff

`fdiff` is described as a comparison tool for files or web snapshots. The ChatGPT records distinguish it from `fpatterns`, which identifies recurring structures rather than simply comparing inputs.

## Usage and source status

```sh
./asx-diff file1 file2
./asx-diff -e --full -o=report.txt file1 file2
```

The recovered Bash/Python script compares supported PDF, TXT, Markdown, DOCX, and JSON inputs. It reports metadata and exact/similar/different page or chunk matches, with optional detailed text diffs and a report under `asx-diff-sub/`. It is a transcript snapshot from `chatgpt-fdiff.txt`; it has not been installed or runtime-tested here.
