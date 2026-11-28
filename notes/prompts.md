# Reusable Prompts

Prompts used recently in this project. Replace the `{...}` placeholders before use.

---

## 1. Goal / Scope / Constraints / Acceptance (read-only analysis)

Use for investigating a failure or locating a change without editing files.

```
Goal: {what to find out, e.g. why tests/test_smoke.py fails}
Scope: {files you may read or change, e.g. read only tests/test_smoke.py; do not modify any file}
Constraints: {language and format, e.g. answer in Chinese; every conclusion must cite its evidence}
Acceptance: {deliverable, e.g. state the failure cause and which line should change}
```

