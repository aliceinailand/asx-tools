# ASX Visual

`asx-visual` creates a per-page visual inventory for PDF files: page count, extracted word count, and embedded-image count. For image files it records pixel dimensions. It writes reports beside each input under `asx-visual-sub/`; it does not perform OCR.

## Source and requirements

Recovered from the standalone `fvisual` Bash script in `AI_DATA/ChatGPT/fvisual`, with the command name and report directory renamed for ASX. PDF processing requires Python 3 with PyMuPDF (`fitz`); image dimension reporting requires Pillow. Bash syntax passed. No behavioral run was performed.
