---
description: Check that every "verified" claim in a JSON claims record has real evidence behind it
argument-hint: <claims.json> [--json]
allowed-tools: Bash(python:*)
---

Run the evidence-record checker on the claims file the user named and report its result.

```
python "${CLAUDE_PLUGIN_ROOT}/tools/checks/evidence.py" $ARGUMENTS
```

Rules for reporting:

- Show each `PASS` or `FAIL` line and its reasons exactly as the tool printed them.
- A pass means the record is internally consistent and the quoted output exists in the saved file. It does not mean the
  claim is true or that the command tests what the claim says. Say so when you report a pass.
- If the user has no claims file yet, explain the record format from `docs/TUTORIAL.md` (section 4) instead of inventing
  one, and do not mark anything `verified` that was not actually run.
- Exit status 2 means the claims file could not be read. Give the message and stop.
