# 02 — Ruff (Code Linting)

**Files in this repository:**
* Configuration: [`pyproject.toml`](../../pyproject.toml)
* Where it runs: [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) (`ruff check .`)

---

## What Is It?

A **linter** is an automated spell-checker and grammar checker for source code. **Ruff** is a modern, extremely fast Python linter.

Instead of actually *running* your app, Ruff reads every `.py` file and flags:
* Unused imports or unused variables
* Syntax mistakes and undefined names
* Messy import ordering
* Lines that violate formatting conventions (like overly long lines)

### Real-World Analogy
Think of Ruff like **spell-check in Microsoft Word or Google Docs**. It doesn't verify that your essay's *facts* are true (that's Pytest's job)—it catches typos, stray words, and formatting mistakes before anyone else even reads it.

---

## Why Is It Important to the CI/CD Workflow?

1. **Fastest possible failure:** Ruff finishes in a fraction of a second—much faster than running full tests or building a Docker image.
2. **Catches sneaky bugs early:** Misspelling a variable name or forgetting an import gets caught immediately.
3. **Keeps the codebase readable:** When multiple beginners or teammates contribute, everyone's code follows the same clean rules.
4. **Better code reviews:** Reviewers can focus on *logic* instead of nitpicking spacing or unused imports.

---

## How It Is Configured Here

Open [`pyproject.toml`](../../pyproject.toml):

```toml
[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "W"]
```

What each setting means:
* `line-length = 100`: Warns if a line exceeds 100 characters.
* `target-version = "py312"`: Tells Ruff this project uses Python 3.12 rules.
* `select = ["E", "F", "I", "W"]`:
  * **`E` / `W`:** Style errors and warnings (pycodestyle).
  * **`F`:** Logic/bug checks like unused imports or undefined names (Pyflakes).
  * **`I`:** Clean, sorted import statements (isort).

---

## Try It Yourself

Make sure your virtual environment is active with `pip install -r app/requirements-dev.txt`, then run:

```bash
ruff check .
```

**Expected output when clean:**
```text
All checks passed!
```

**Break & Fix Experiment:**
1. Add `import os` at the top of `app/finance.py` (where it isn't used).
2. Run `ruff check .` → Ruff flags `F401 [*] 'os' imported but unused`.
3. Remove the line (or run `ruff check --fix .` to let Ruff auto-fix safe issues) and run `ruff check .` again.

---

## Common Beginner Questions

**Q: If Ruff passes, does that mean my app has zero bugs?**
A: No! Ruff only checks code *structure and syntax*. You still need **Pytest** to verify that your app's behavior (like balance calculations) is actually correct.

---

**Previous:** [01 — GitHub Actions & `act`](../01-github-actions/README.md) · **Next:** [03 — Pytest (Testing)](../03-pytest-testing/README.md)
