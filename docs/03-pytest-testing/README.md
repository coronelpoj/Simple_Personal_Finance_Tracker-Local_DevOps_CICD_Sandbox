# 03 — Pytest (Automated Testing)

**Files in this repository:**
* Test suite: [`tests/test_finance.py`](../../tests/test_finance.py)
* Configuration: [`pyproject.toml`](../../pyproject.toml)
* Where it runs: [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) (`pytest -v`)

---

## What Is It?

**Pytest** is a tool that automatically runs small Python functions whose job is to test your *real* application code.

Instead of manually opening the website, typing in a salary, typing in rent, and checking the balance with a calculator every time you edit a line of code, Pytest does all of that in milliseconds and prints `PASSED` or `FAILED`.

### Real-World Analogy
Think of Pytest as a **crash-test checklist for a car** before it leaves the factory: press the brake pedal—did the car stop? Turn the key—did the engine start? Enter a negative expense—did the app reject it?

---

## Why Is It Important to the CI/CD Workflow?

1. **Prevents regressions (breaking old features):** You can change code confidently because Pytest instantly warns you if you accidentally broke something that used to work.
2. **Proves the app works without a browser:** Pytest tests both the math logic (`FinanceTracker`) and the web routes (`/health`, `/`, `/api/summary`).
3. **Acts as a safety gate:** In CI, if even **one** test fails, the entire pipeline stops—broken code is never built into a Docker image or deployed.

---

## What Our Tests Check

Open [`tests/test_finance.py`](../../tests/test_finance.py). It covers two types of tests:

### 1. Unit Tests (Testing small pieces of logic)
* `test_tracker_summary_calculations`: Adds salary (\$2000), rent (\$800), and dinner (\$200), then asserts balance is `1000.00` and Housing is `80.0%` of expenses.
* `test_tracker_delete_transaction`: Verifies deleting an entry actually removes it.
* `test_tracker_rejects_invalid_inputs`: Uses `@pytest.mark.parametrize` to test **5 bad inputs at once** (blank description, zero amount, negative amount, text instead of a number, invalid type).

### 2. API & Route Tests (Testing the Flask web app)
* `test_health_endpoint`: Confirms `GET /health` returns HTTP `200` and `{"status": "ok"}`.
* `test_api_create_and_summary_flow`: Sends a JSON `POST` to `/api/transactions` and checks that `/api/summary` updates.
* `test_api_rejects_bad_payload`: Confirms invalid JSON returns HTTP `400` instead of crashing with HTTP `500`.
* `test_homepage_renders`: Confirms `GET /` loads the HTML dashboard cleanly.

And in [`pyproject.toml`](../../pyproject.toml):
```toml
[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
```
This tells Pytest where to find your tests (`tests/`) and ensures `from app.finance import ...` works cleanly.

---

## Try It Yourself

Make sure your virtual environment is active with `pip install -r app/requirements-dev.txt`, then run:

```bash
pytest -v
```
*(The `-v` flag means **verbose**, so you see the name and result of every single test.)*

**Break & Fix Experiment:**
1. Open `app/finance.py` and change `balance = round(total_income - total_expenses, 2)` to use `+` instead of `-`.
2. Run `pytest -v` → Watch `test_tracker_summary_calculations` turn **FAILED** and show you the exact mismatch!
3. Change it back to `-` and re-run `pytest -v`.

---

## Common Beginner Questions

**Q: Why is `seed=False` used in most tests?**
A: So each test starts with a clean, empty tracker and predictable numbers. That way adding or removing sample data later won't break unrelated tests.

---

**Previous:** [02 — Ruff (Linting)](../02-ruff-linting/README.md) · **Next:** [04 — Docker (`Dockerfile` & `.dockerignore`)](../04-docker/README.md)
