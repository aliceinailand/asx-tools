# ASX Index

`asx-index` inspects each supplied file and writes a report beside it in `asx-index-sub/`. The recovered shell script records path, byte size, modification time, and SHA-256. For PDFs it also reports page-level text extraction coverage and image presence, helping identify pages that may need OCR or review.

## Usage

```sh
./asx-index FILE [FILE ...]
```

The script requires Bash and uses `stat`, `sha256sum`, and Python with PyMuPDF (`fitz`) for PDF metrics. It does not perform OCR. Missing paths are reported as skipped by the recovered version.

## Source status

This is the standalone `findex` script found in the ChatGPT FTools folder, renamed to `asx-index`. The generated report directory was renamed from `findexsub` to `asx-index-sub`. No behavior test or clean-install test is claimed for this publication.

The merged PDF export also contains a separate `findexmath` helper, but its extracted Python text has damaged indentation and it is not wired to this standalone script. It was left out rather than published as runnable code.
