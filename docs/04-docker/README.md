# 04 — Docker (`Dockerfile` & `.dockerignore`)

**Files in this repository:**
* Recipe: [`Dockerfile`](../../Dockerfile)
* Exclusion list: [`.dockerignore`](../../.dockerignore)

---

## What Is It?

**Docker** packages your application **together with everything it needs to run**—the Python version, libraries (`Flask`, `Gunicorn`), and your code—into a single portable bundle called a **container image**.

When you run that image, Docker starts an isolated **container** on your computer.

### Key Terms for Beginners
* **`Dockerfile`:** The *recipe* (instructions to build the image).
* **Image:** The *frozen snapshot* built from the recipe (like a `.zip` or blueprint).
* **Container:** A *running copy* of the image (you can run 1 or 100 containers from the same image).

### Real-World Analogy
Think of a **shipping container** on a cargo ship. Before shipping containers existed, moving goods between trucks, trains, and ships was chaotic. With a standardized container, it works identically everywhere. Docker does the exact same thing for software!

---

## Why Is It Important to the CI/CD Workflow?

1. **Solves "it works on my machine":** Whether someone is on Windows, macOS, or a Linux cloud server, the app runs inside the exact same Python 3.12 Linux environment.
2. **Easy to ship & roll back:** You deploy one versioned image (`personal-finance:1.0.0`) instead of manually copying loose files and installing packages on servers.
3. **Isolation & security:** Running inside a container separates the app from your host computer's files and settings.

---

## Line-by-Line Walkthrough of Our `Dockerfile`

Open [`Dockerfile`](../../Dockerfile):

1. `FROM python:3.12-slim`
   Starts from an official, lightweight (`slim`) Python 3.12 image—smaller images download faster and have fewer security risks.
2. `ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 ...`
   Prevents Python from writing unnecessary `.pyc` cache files and ensures logs appear immediately in `docker logs`.
3. `WORKDIR /workspace`
   Creates and moves into `/workspace` inside the container.
4. `COPY app/requirements.txt ./app/requirements.txt` & `RUN pip install --no-cache-dir -r app/requirements.txt`
   Installs **only runtime dependencies** (`flask`, `gunicorn`)—we intentionally skip `pytest` and `ruff` to keep the production image smaller and safer! Copying `requirements.txt` *before* the rest of the code lets Docker reuse its build cache when only your Python code changes.
5. `COPY app/ ./app/`
   Copies the application code into the image.
6. `RUN useradd ... appuser` & `USER appuser`
   **Security best practice:** Instead of running the web app as `root` (full admin inside the container), it runs as a restricted regular user (`appuser`).
7. `EXPOSE 8000`
   Documents that the app listens on port `8000`.
8. `HEALTHCHECK ...`
   Teaches Docker how to check if the app is healthy by calling `http://127.0.0.1:8000/health`.
9. `CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app.app:app"]`
   Starts the app using **Gunicorn** (a production-ready web server) instead of Flask's development server.

### What Is `.dockerignore`?
[`.dockerignore`](../../.dockerignore) works just like `.gitignore`, but for Docker builds. It stops unnecessary files (`.git`, `tests`, `README.md`, `.venv`) from being copied into the image—keeping builds fast and preventing accidental leaks.

---

## Try It Yourself

```bash
# Build the image from the Dockerfile
docker build -t localhost:5000/personal-finance:latest .

# See the image you just created (and its size!)
docker images localhost:5000/personal-finance

# Run a temporary container from it
docker run --rm -p 8000:8000 localhost:5000/personal-finance:latest
```
Open `http://localhost:8000` in your browser, then press `Ctrl + C` to stop it.

---

**Previous:** [03 — Pytest (Testing)](../03-pytest-testing/README.md) · **Next:** [05 — Trivy (Security Scanning)](../05-trivy-security-scan/README.md)
