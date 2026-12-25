# 05 — Trivy (Security Vulnerability Scanning)

**Where it runs:** [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) (inside the `build-and-scan` job)

---

## What Is It?

**Trivy** (by Aqua Security) is a free, open-source **security scanner**. In this project, it inspects your built Docker image and checks both:
* **Operating system packages** inside `python:3.12-slim` (Debian Linux packages)
* **Python libraries** (`flask`, `gunicorn`, and their dependencies)

It compares every installed version against public databases of known security flaws—called **CVEs** (Common Vulnerabilities and Exposures)—and prints a readable report showing what is vulnerable and whether a fixed version exists.

### Real-World Analogy
Think of Trivy as an **airport X-ray scanner** for your shipping container. Even if your own app code is spotless (passed Ruff & Pytest), one of the third-party libraries or base OS packages packed inside your container could have a known flaw. Trivy spots it before the container ships!

---

## Why Is It Important to the CI/CD Workflow?

1. **Shift-Left Security (DevSecOps):** Catching vulnerabilities *inside* the CI pipeline is far cheaper and safer than discovering them after hackers find your live server.
2. **Protects against hidden dependencies:** Most apps depend on dozens of open-source packages you didn't write yourself.
3. **Clear upgrade guidance:** Trivy tells you the exact package name, severity (`LOW`, `MEDIUM`, `HIGH`, `CRITICAL`), and the fixed version to upgrade to.

---

## How It Is Configured Here

In [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml):

```yaml
docker run --rm \
  -v /var/run/docker.sock:/var/run/docker.sock \
  aquasec/trivy:latest image \
  --severity HIGH,CRITICAL \
  --exit-code 0 \
  personal-finance:ci
```

What each flag means:
* `docker run --rm aquasec/trivy:latest`: Runs Trivy inside a temporary Docker container (so you don't have to install Trivy manually!).
* `-v /var/run/docker.sock:/var/run/docker.sock`: Lets the Trivy container ask your local Docker engine to inspect `personal-finance:ci`.
* `--severity HIGH,CRITICAL`: Focuses the report on the most serious issues instead of flooding you with low-priority noise.
* `--exit-code 0`: Reports findings **without blocking the pipeline** (friendly for a learning repo).

> **Production Tip (Strict Gate):** In real production pipelines, teams change `--exit-code 0` to `--exit-code 1` (often paired with `--ignore-unfixed`) so the pipeline **automatically fails** if a fixable `HIGH` or `CRITICAL` vulnerability is detected.

---

## Try It Yourself

After building your image (see Guide 04), run:

```bash
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image --severity HIGH,CRITICAL localhost:5000/personal-finance:latest
```

---

## Common Beginner Questions

**Q: Trivy found a vulnerability in `python:3.12-slim` that I didn't write—what do I do?**
A: That is super normal! You can either rebuild with the latest base image (`docker build --pull ...`), upgrade the specific package in `app/requirements.txt`, or switch to an even smaller base image.

**Q: Does Trivy need an internet connection?**
A: Yes on its first run (or occasionally) so it can download its free vulnerability database.

---

**Previous:** [04 — Docker (`Dockerfile` & `.dockerignore`)](../04-docker/README.md) · **Next:** [06 — Container Registry](../06-container-registry/README.md)
