# ASX OCR

`asx-ocr` runs OCR on supported PDFs and image files. For PDFs it renders each page and emits combined recognized text plus a CSV with per-page character counts and snippets. For images it emits recognized text and a one-row CSV. Outputs are written beside each input under `asx-ocr-sub/`.

## Source and requirements

Recovered from the standalone `focr` Bash script in `AI_DATA/ChatGPT/focr`, with the command name and output directory renamed for ASX. It requires Python 3, PyMuPDF, Pillow, `pytesseract`, and the Tesseract executable for OCR. If OCR is unavailable, the recovered script writes empty text and CSV output. Bash syntax passed. No behavioral run was performed.
