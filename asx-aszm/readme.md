# ASX ASZM

`asx-aszm` combines available metadata from the ASX Index, ASX OCR, and ASX Visual reports into a human-readable classification summary. It labels files using simple categories such as `TEXT`, `IMAGE_ONLY`, `VISUAL_CORE`, and `OCR_TEXT`; these are routing hints, not a correctness or evidence-quality determination.

## Source and requirements

Recovered from the standalone `faszm` Bash script in `AI_DATA/ChatGPT/faszm`. References and output directories were renamed to match the ASX Index, OCR, and Visual tools. It requires standard Bash utilities and consumes those tools' report files when present. Bash syntax passed; no behavioral run was performed.
