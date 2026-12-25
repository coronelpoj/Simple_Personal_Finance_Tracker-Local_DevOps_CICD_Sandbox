# 01 — GitHub Actions & `act` (Pipeline Automation)

**File in this repository:** [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml)

---

## What Is It?

* **GitHub Actions** is a free robot built into GitHub. Whenever you push code or open a pull request, GitHub spins up a temporary virtual computer (called a **runner**), reads your `.yml` instruction file, and runs every command you listed.
* **`act`** is a free command-line tool that reads the *exact same* `.github/workflows/ci.yml` file and runs it **locally on your machine** inside Docker.

### Real-World Analogy
Think of **GitHub Actions** as the **conveyor belt controller** in a factory. It doesn't do the welding or painting itself—instead, it decides *what order* the stations run in (`Lint → Test → Build → Scan → Publish`) and stops the line if any station fails.

---

## Why Is It Important to the CI/CD Workflow?

Without an automation engine, developers have to remember to run tests, security scans, and builds by hand before every release. Humans forget—especially under pressure.

GitHub Actions guarantees:
1. **Consistency:** Every code change goes through the exact same checklist.
2. **Fast feedback:** If someone pushes broken code, a red `❌` appears in minutes before it reaches users.
3. **Traceable logs:** Every build step is recorded, so you can see *why* something failed.
4. **No "works on my machine" surprises:** Every run starts from a brand-new, clean environment.

---

## How It Works in This Project

Open [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml). It has three main sections:

### 1. Triggers (`on:`)
```yaml
on:
  push:
    branches: ["main"]
  pull_request:
    branches: ["main"]
  workflow_dispatch:
```
* `push`: Runs automatically when code lands on `main`.
* `pull_request`: Checks proposed changes *before* they are merged into `main`.
* `workflow_dispatch`: Lets you click a **"Run workflow"** button manually in GitHub.

### 2. Jobs (The 3 Stations)
| Job Name | Runs After | What It Does |
| :--- | :--- | :--- |
| `lint-and-test` | *(Starts first)* | Installs Python 3.12, runs **Ruff** and **Pytest**. |
| `build-and-scan` | `needs: lint-and-test` | Builds the **Docker** image, scans it with **Trivy**, and smoke-tests `/health`. |
| `publish-ghcr` | `needs: build-and-scan` | Pushes the verified image to GitHub Container Registry (`ghcr.io`)—*only* on real pushes to `main` (skipped in `act` and PRs). |

Notice the `needs:` keyword: if `lint-and-test` fails, `build-and-scan` **never runs**. That saves time and stops broken code early!

### 3. Permissions (`permissions:`)
```yaml
permissions:
  contents: read
  packages: write
```
This tells GitHub to give the robot only what it needs: permission to **read** your code and **write** (upload) container images to `ghcr.io`.

---

## Try It Yourself

* **On GitHub:** Push this repo to GitHub, then click the **Actions** tab to watch each job turn green or red.
* **Locally with `act`:**
  ```bash
  # Run just the Lint & Test job
  act -j lint-and-test

  # Or run the whole workflow locally
  act
  ```

---

## Common Beginner Questions

**Q: Does GitHub Actions cost money?**
A: No—for **public** repositories, GitHub Actions is free with unlimited minutes.

**Q: Why is there `!env.ACT` in the `publish-ghcr` job?**
A: So that when you test the workflow locally with `act`, it skips trying to log into GitHub's cloud registry (`ghcr.io`).

---

**Next guide:** [02 — Ruff (Linting)](../02-ruff-linting/README.md)
