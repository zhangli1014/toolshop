# Prompt Library

Organized by purpose. Each template uses placeholders in square brackets. When you change the file or feature, replace only the bracketed parts.


## 1. Understanding Code

### 1.1 Explain project structure (no file changes)
Goal: Understand the directory structure of [project name] and the purpose of each file.
Scope: Read the current directory only. Do not modify any files.
Constraints: Answer in English. For each item, cite the file path.
Acceptance criteria: List each file or folder and its purpose. Flag any parts that are not yet implemented.

**When to use:** When first looking at an unfamiliar project.
**Result:** Good. Builds an overview quickly, but verify that the paths it cites actually exist.

## 2. Writing Tests

### 2.1 Generate tests for a specific feature
Goal: Write [number] tests for [page or feature], covering [specific scenarios].
Scope: Create [file name] under tests/ only. Do not modify other files.
Constraints: Use pytest and the Playwright sync API. Manage the browser with fixtures. Do not use time.sleep. Each test must run independently.
Acceptance criteria: Every assertion has a clear expected result. `pytest -v` passes.

**When to use:** When you need a quick test skeleton for a new page.
**Result:** Reasonable skeleton, but assertions are often too loose. Check each one line by line.
### 2.2 Make a single, targeted change
Goal: Change [old content] to [new content] in [file].
Scope: Change only this one location. Do not change other code.
Constraints: Before editing, state the line number you plan to change.
Acceptance criteria: `git diff` shows only this change.

**When to use:** Small, contained edits such as updating an expected title or a constant.
**Result:** Very good. The change stays in scope.

## 3. Analyzing Failures

### 3.1 Analyze pytest failure output (no code changes)
Goal: Analyze the failure output below and identify the two most likely causes.
Scope: Base the analysis only on the output provided. Do not modify any files.
Constraints: Justify each cause with evidence. Give a verification step for each.
Acceptance criteria: Two causes, each with a runnable verification step.

```
[paste pytest output]
```

**When to use:** When a test fails. Use it to generate hypotheses, then verify them yourself.
**Result:** Useful for hypotheses, but sometimes gives wrong conclusions. Verify every one.


