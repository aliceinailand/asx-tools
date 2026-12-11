# ASX Read

The ChatGPT FTools record describes `fread` as a file-reading/retrieval layer, with integrity metadata such as SHA-256 discussed as a desired responsibility. Later ASX-facing naming was still under discussion in the source record.

## Source status

No complete standalone retrieval command was present in the reviewed ChatGPT folder. The folder does contain `asx-read-repo-code-profile.py`, a separate local codebase-mapping helper recovered from a FRead integration transcript. It reports dependency relationships, candidate patterns, and architecture summaries; it does not implement general file retrieval or the described FRead interface. Its Python syntax was checked, but its behavior was not run.
