# Beginner's Guide to Every CI/CD Component in This Project

Welcome! If you are brand new to **DevOps** and **CI/CD**, these guides explain every single tool and file in this repository from scratch—in plain English, using real-world analogies, and pointing directly to the files you can open and experiment with.

---

## First: What Are DevOps and CI/CD?

* **DevOps** is the practice of combining software **Dev**elopment (writing code) and IT **Op**erations (running and monitoring code) so teams can ship updates quickly, safely, and reliably.
* **CI (Continuous Integration):** Automatically checking, testing, and packaging your code every time you save a change. Think of it as an **automated factory quality inspector**.
* **CD (Continuous Delivery / Deployment):** Automatically sending that verified package to a storage shelf (registry) and starting it up where users can reach it.

---

## Read the Guides in Pipeline Order

Follow the pipeline from left to right—each folder has its own `README.md`:

| Order | Component | What Question It Answers | Guide |
| :---: | :--- | :--- | :--- |
| 1 | **GitHub Actions & `act`** | *Who runs all the checks automatically?* | [01-github-actions/README.md](./01-github-actions/README.md) |
| 2 | **Ruff (Linting)** | *Is the code clean and free of obvious mistakes?* | [02-ruff-linting/README.md](./02-ruff-linting/README.md) |
| 3 | **Pytest (Testing)** | *Does the app's math and API actually work?* | [03-pytest-testing/README.md](./03-pytest-testing/README.md) |
| 4 | **Docker (`Dockerfile` & `.dockerignore`)** | *How do we make it run the same on every computer?* | [04-docker/README.md](./04-docker/README.md) |
| 5 | **Trivy (Security Scanning)** | *Are there known security holes inside our package?* | [05-trivy-security-scan/README.md](./05-trivy-security-scan/README.md) |
| 6 | **Container Registry (`registry:2` & `ghcr.io`)** | *Where do we store finished app packages?* | [06-container-registry/README.md](./06-container-registry/README.md) |
| 7 | **Docker Compose (Orchestration)** | *How do we start all services with one command?* | [07-docker-compose/README.md](./07-docker-compose/README.md) |
| 8 | **Health Checks & Uptime Kuma** | *How do we know the running app is actually alive?* | [08-health-checks-and-monitoring/README.md](./08-health-checks-and-monitoring/README.md) |

---

## How Everything Connects

```text
You edit code
    │
    ▼
[1. GitHub Actions / act]  ── orchestrates the whole assembly line
    │
    ├─► [2. Ruff]          ── checks code style & simple bugs
    ├─► [3. Pytest]        ── tests finance logic & web endpoints
    ├─► [4. Docker Build]  ── packs the app into a portable container image
    ├─► [5. Trivy]         ── scans the image for known vulnerabilities
    ├─► [8. Smoke Test]    ── starts it briefly & checks /health
    └─► [6. Registry]      ── stores the finished image (localhost:5000 or ghcr.io)
                                     │
                                     ▼
                          [7. Docker Compose]  ── deploys & runs the app
                                     │
                                     ▼
                          [8. Uptime Kuma]     ── watches /health continuously
```

---

When you're ready to go back to the hands-on commands, return to the main [README.md](../README.md).
