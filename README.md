# Personal Finance Tracker — Local DevOps CI/CD Sandbox

A **100% free, single-machine** DevOps CI/CD starter project. Any developer can clone this repository, understand how each stage of a CI/CD pipeline works, and replicate the entire build, test, security scan, registry push, and deployment workflow locally on one Machine.

No cloud account, no credit card, no external database, and no multi-machine setup required.

---

## Architecture Overview

```text
  Code Change (Python + Flask)
         │
         ▼
  ┌──────────────────────────────────────────────────────────┐
  │                 CI PIPELINE (GitHub Actions / act)       │
  │                                                          │
  │  1. Lint (Ruff) ──► 2. Unit & API Tests (Pytest)         │
  │                           │                              │
  │                           ▼                              │
  │  3. Docker Build ──► 4. Vulnerability Scan (Trivy)       │
  │                           │                              │
  │                           ▼                              │
  │  5. Smoke Test (/health) ──► 6. Push Image to Registry   │
  └──────────────────────────────────────────────────────────┘
         │                                    │
         │ (Local Offline Sandbox)            │ (GitHub Cloud)
         ▼                                    ▼
   localhost:5000                        ghcr.io (Free)
   (Docker registry:2)
         │
         ▼
  ┌──────────────────────────────────────────────────────────┐
  │                 CD / DEPLOYMENT (Docker Compose)         │
  │                                                          │
  │  • Personal Finance Web App ──► http://localhost:8000    │
  │  • Optional Monitoring (Uptime Kuma) ─► localhost:3001   │
  └──────────────────────────────────────────────────────────┘
```

---

## Tools Used (All Free & Open Source)

| Tool | Purpose | Why It's Here |
| :--- | :--- | :--- |
| **Python 3.12 + Flask** | Sample Web App | Simple personal finance tracker (no DB needed) with a web UI, JSON API, and `/health` endpoint. |
| **Ruff** | Linter | Fast code style & bug check before tests even run. |
| **Pytest** | Test Runner | Verifies balance math, input validation, `/health`, and API endpoints. |
| **Docker + Docker Compose** | Packaging & Local Sandbox | Packages the app and runs a private local registry + app + optional monitoring on one machine. |
| **Trivy** | Security Scanner | Scans the built Docker image for known OS and Python vulnerabilities. |
| **GitHub Actions + `act`** | CI Automation | Runs `.github/workflows/ci.yml` in the cloud on GitHub or locally via `act`. |
| **Uptime Kuma** *(Optional)* | Monitoring | Visual dashboard that pings `/health` to confirm your deployed app stays online. |

---

## Beginner Guides (Learn Every Component from Scratch)

New to DevOps or CI/CD? Start with the **[Beginner's Guide Hub (`docs/README.md`)](./docs/README.md)**, or jump straight into any component:

1. [GitHub Actions & `act`](./docs/01-github-actions/README.md) — Pipeline automation
2. [Ruff](./docs/02-ruff-linting/README.md) — Code linting & style checks
3. [Pytest](./docs/03-pytest-testing/README.md) — Automated unit & API testing
4. [Docker (`Dockerfile` & `.dockerignore`)](./docs/04-docker/README.md) — Containerizing the app
5. [Trivy](./docs/05-trivy-security-scan/README.md) — Security vulnerability scanning
6. [Container Registry (`registry:2` & `ghcr.io`)](./docs/06-container-registry/README.md) — Storing & versioning images
7. [Docker Compose](./docs/07-docker-compose/README.md) — Running all services locally
8. [Health Checks & Uptime Kuma](./docs/08-health-checks-and-monitoring/README.md) — Smoke testing & monitoring

---

## Prerequisites

Install these free tools on your computer:
1. **[Git](https://git-scm.com/)**
2. **[Docker](https://www.docker.com/products/docker-desktop/)** *(or [Rancher Desktop](https://rancherdesktop.io/) / [Podman Desktop](https://podman-desktop.io/))*
3. **Optional (for running without Docker or running GitHub Actions locally):**
   * **[Python 3.12+](https://www.python.org/downloads/)** (to run `pytest` and `ruff` directly)
   * **[`act`](https://github.com/nektos/act)** (to execute `.github/workflows/ci.yml` locally)

---

## Quick Start (Run the Sandbox in 2 Minutes)

Start the local registry and the Personal Finance web app with Docker Compose:

```bash
docker compose up -d --build
```

Then open your browser:
* **Personal Finance Web App:** http://localhost:8000
* **Health Check Endpoint:** http://localhost:8000/health
* **JSON Summary API:** http://localhost:8000/api/summary

To stop everything when you are done:

```bash
docker compose down
```

---

## Step-by-Step Local CI/CD Lab

Follow these steps to **replicate every CI/CD stage manually** on your machine and see what happens under the hood.

### Stage 1: Lint & Unit Tests (CI Quality Gate)

Create a virtual environment (or use your local Python), install dev dependencies, and run `ruff` and `pytest`:

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r app/requirements-dev.txt
ruff check .
pytest -v
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r app/requirements-dev.txt
ruff check .
pytest -v
```

> **What you just proved:** Broken math or syntax errors are caught in seconds before any container is built.

---

### Stage 2: Build the Docker Image (CI Packaging)

Build the production container image (uses `python:3.12-slim` and runs as a non-root `appuser`):

```bash
docker build -t localhost:5000/personal-finance:latest .
```

---

### Stage 3: Security Vulnerability Scan (DevSecOps)

Scan your newly built image using **Trivy** inside Docker (no extra install needed):

```bash
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image --severity HIGH,CRITICAL localhost:5000/personal-finance:latest
```

*(Want your pipeline to fail automatically when critical CVEs are found? Change `--exit-code 0` to `--exit-code 1` in `.github/workflows/ci.yml`.)*

---

### Stage 4: Push to Your Local Offline Registry

1. Start only the local container registry:
   ```bash
   docker compose up -d registry
   ```
2. Push your tested & scanned image to `localhost:5000`:
   ```bash
   docker push localhost:5000/personal-finance:latest
   ```
3. Verify the image is stored in your local registry:
   ```bash
   curl http://localhost:5000/v2/_catalog
   ```
   Expected output: `{"repositories":["personal-finance"]}`

---

### Stage 5: Deploy & Smoke Test (CD)

Pull and start the app from your local registry:

```bash
docker compose pull app
docker compose up -d app
curl -f http://localhost:8000/health
```

---

### Stage 6 (Optional): Visual Uptime Monitoring

Start **Uptime Kuma** using the `monitoring` profile:

```bash
docker compose --profile monitoring up -d
```

1. Open http://localhost:3001 and create a local admin account.
2. Click **Add New Monitor**:
   * **Monitor Type:** `HTTP(s)`
   * **Friendly Name:** `Personal Finance App`
   * **URL:** `http://app:8000/health` *(uses Docker Compose's internal service name)*
3. Watch it check your app's health in real time.

---

## Running `.github/workflows/ci.yml` Automatically

### Option A: Locally with `act`
If you have [`act`](https://github.com/nektos/act) installed, run the GitHub Actions workflow locally:

```bash
# Run just the Lint & Test job
act -j lint-and-test

# Or run the full workflow
act
```

### Option B: On GitHub (Free for Public Repos)
1. Fork or push this repository to your GitHub account.
2. Open the **Actions** tab in GitHub.
3. On every push or pull request to `main`, GitHub runs:
   * `lint-and-test` (`ruff` + `pytest`)
   * `build-and-scan` (`docker build` + `Trivy` + `/health` smoke test)
   * `publish-ghcr` (pushes the final image to `ghcr.io/<your-username>/personal-finance` on `main`)

---

## Hands-On "Break & Fix" Exercises

Try these to see why each CI/CD stage exists:

1. **Break the Business Logic (`pytest` catches it):**
   * Open `app/finance.py` and change `balance = round(total_income - total_expenses, 2)` to `+` instead of `-`.
   * Run `pytest -v` → `test_tracker_summary_calculations` fails immediately! Revert the line and re-run.
2. **Break Code Style (`ruff` catches it):**
   * Add an unused `import os` at the top of `app/finance.py`.
   * Run `ruff check .` → Ruff flags `F401 'os' imported but unused`. Remove it and re-run.
3. **Verify Health Check Monitoring:**
   * Run `docker compose stop app` while Uptime Kuma is watching `http://app:8000/health`, see the alert turn red, then run `docker compose start app` to watch it recover.

---

## Project Structure

```text
.
├── .github/workflows/ci.yml   # GitHub Actions & act pipeline definition
├── app/
│   ├── __init__.py
│   ├── app.py                 # Flask routes, JSON API, and /health endpoint
│   ├── finance.py             # Core income/expense/balance logic
│   ├── requirements.txt       # Runtime Python dependencies
│   ├── requirements-dev.txt   # Runtime + pytest & ruff
│   └── templates/
│       └── index.html         # Single-page UI (HTML + CSS, no build step)
├── tests/
│   ├── __init__.py
│   └── test_finance.py        # Unit & API endpoint tests
├── docs/                      # Beginner-friendly README guides for every CI/CD component
│   ├── README.md
│   ├── 01-github-actions/README.md
│   ├── 02-ruff-linting/README.md
│   ├── 03-pytest-testing/README.md
│   ├── 04-docker/README.md
│   ├── 05-trivy-security-scan/README.md
│   ├── 06-container-registry/README.md
│   ├── 07-docker-compose/README.md
│   └── 08-health-checks-and-monitoring/README.md
├── .dockerignore
├── .gitignore
├── Dockerfile                 # Multi-layer slim Python image with non-root user
├── docker-compose.yml         # Local registry, app, and optional Uptime Kuma
├── pyproject.toml             # Pytest and Ruff configuration
└── README.md                  # Full guide & lab exercises
```
