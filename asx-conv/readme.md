# ASX Convert

The recorded `fconv` purpose is file conversion. The ChatGPT lane explicitly distinguishes conversion from compression, merging, splitting, and chunking.

## Usage and dependencies

```sh
./asx-conv --help
./asx-conv pdf_to_txt FILE.pdf
./asx-conv -r docx_to_pdf DIRECTORY
```

The recovered Bash script dispatches format tasks to local converters. Depending on the selected task, it expects tools such as FFmpeg, Poppler, LibreOffice, Pandoc, ImageMagick, Python, and faster-whisper. The code is a conversation-export snapshot from `chatgpt-fconv-tools.txt`; it has not been installed or runtime-tested as part of this repository.
