---
description: Check that the DOIs, arXiv IDs and URLs in a text file exist
argument-hint: <text-file> [--no-network] [--json]
allowed-tools: Bash(python:*)
---

Run the citation existence checker on the file the user named and report its result.

```
python "${CLAUDE_PLUGIN_ROOT}/tools/checks/citations.py" $ARGUMENTS
```

Rules for reporting:

- Show each status exactly as the tool printed it (RESOLVES, NOT_FOUND or UNVERIFIED).
- RESOLVES means the identifier exists. It does not mean the source supports the claim. For DOIs and arXiv IDs the tool
  prints the registered title; point out any title that does not match what the text says it cites.
- UNVERIFIED means the check could not be completed (network error, rate limit, `--no-network`). Never describe it as
  "not found" or as fabricated.
- If the tool exits with an error, such as an unreadable file, give its message and stop. Do not guess results.
