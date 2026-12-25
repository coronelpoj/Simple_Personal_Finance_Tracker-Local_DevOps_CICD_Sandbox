# 08 — Health Checks, Smoke Tests & Uptime Kuma (Monitoring)

**Where it lives in this repository:**
* Health endpoint: [`app/app.py`](../../app/app.py) (`GET /health`)
* Docker health check: [`Dockerfile`](../../Dockerfile) & [`docker-compose.yml`](../../docker-compose.yml)
* CI smoke test: [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) (`curl -f http://localhost:18000/health`)
* Visual monitor: [`docker-compose.yml`](../../docker-compose.yml) (`uptime-kuma` service)

---

## What Is It?

Deploying a container doesn't automatically guarantee the app inside is working! A container can say "Running" even if Python crashed or got stuck while starting.

This project uses **three layers** to verify the app is truly alive:
1. **`/health` Endpoint:** A tiny, fast web route built into Flask that replies with HTTP `200 OK` and JSON:
   ```json
   {
     "status": "ok",
     "version": "1.0.0",
     "transaction_count": 4
   }
   ```
2. **Smoke Test (during CI):** Right after building the image, GitHub Actions starts a temporary container, waits 3 seconds, and runs `curl -f http://localhost:18000/health`. If it doesn't respond cleanly, the pipeline fails before publishing!
3. **Uptime Kuma (after CD):** A free, self-hosted monitoring dashboard that pings `http://app:8000/health` on a schedule and displays green/red status graphs and uptime history.

### Real-World Analogy
Think of `/health` like a **heartbeat check**.
* The **CI smoke test** checks for a heartbeat *before* the patient leaves the hospital.
* **Docker `HEALTHCHECK`** and **Uptime Kuma** act like the **bedside heart monitor** that keeps watching continuously afterward and alerts you if anything goes wrong.

---

## Why Is It Important to the CI/CD Workflow?

DevOps doesn't end when you deploy (`CD`)—you must **observe** your app after it goes live:
1. **Catches packaging bugs that unit tests miss:** For example, forgetting to include a dependency in `app/requirements.txt` might pass locally in `.venv` but crash inside Docker—the smoke test catches it instantly!
2. **Faster incident detection:** With Uptime Kuma, you know your app went down *before* your users complain.
3. **Verifies the running version:** Including `"version"` in `/health` lets you quickly confirm which release is currently live.

---

## Try It Yourself

### 1. Check `/health` directly
With the app running (`docker compose up -d --build`), visit `http://localhost:8000/health` or run:

```bash
curl http://localhost:8000/health
```

### 2. Check Docker's built-in health status
```bash
docker compose ps
```
Look for `(healthy)` next to `personal-finance-app`.

### 3. Watch it live in Uptime Kuma (Optional)
```bash
docker compose --profile monitoring up -d
```
1. Open `http://localhost:3001` and create a local admin account.
2. Click **Add New Monitor**:
   * **Monitor Type:** `HTTP(s)`
   * **Friendly Name:** `Personal Finance App`
   * **URL:** `http://app:8000/health` *(uses Docker Compose's internal service name!)*
3. **Test an outage:** Run `docker compose stop app` → watch Uptime Kuma turn **red (Down)**.
4. Run `docker compose start app` → watch it turn **green (Up)** again!

---

## Common Beginner Questions

**Q: Why use `http://app:8000/health` in Uptime Kuma instead of `http://localhost:8000/health`?**
A: Inside the `uptime-kuma` container, `localhost` means *Uptime Kuma itself*—not your machine or the Flask app! Docker Compose lets containers talk to each other using their service name (`app`).

---

**Previous:** [07 — Docker Compose](../07-docker-compose/README.md) · **Back to Index:** [docs/README.md](../README.md)
