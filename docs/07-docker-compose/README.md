# 07 — Docker Compose (Local Deployment & Orchestration)

**File in this repository:** [`docker-compose.yml`](../../docker-compose.yml)

---

## What Is It?

**Docker Compose** is a tool that lets you define and run **multiple Docker containers together** using a single YAML configuration file (`docker-compose.yml`) and a single command (`docker compose up`).

Instead of typing long `docker run -p ... -e ... -v ... --network ...` commands for every service and memorizing them, everything is written down clearly as code.

### Real-World Analogy
If a single Docker container is a **musician**, Docker Compose is the **sheet music** that tells the whole band (`registry`, `app`, and `uptime-kuma`) when to start, which ports to use, how to talk to each other, and what to do if someone stops playing.

---

## Why Is It Important to the CI/CD Workflow?

1. **One-command setup:** Anyone who clones your repo can spin up the entire sandbox on one machine with `docker compose up -d --build`.
2. **Infrastructure as Code (IaC):** Ports, environment variables, health checks, and volumes live in Git alongside your app—easy to review, share, and reproduce.
3. **Built-in private networking:** Containers in the same Compose file can find each other by **service name**. For example, `uptime-kuma` checks `http://app:8000/health` instead of needing hard-coded IP addresses!
4. **Automatic restarts:** Setting `restart: unless-stopped` tells Docker to bring a container back up if it crashes unexpectedly.

---

## What Services Live in Our `docker-compose.yml`?

| Service | Image | Port on Your PC | Role |
| :--- | :--- | :--- | :--- |
| `registry` | `registry:2` | `localhost:5000` | Stores your built Docker images locally. |
| `app` | `localhost:5000/personal-finance:latest` | `localhost:8000` | Runs the Personal Finance Tracker web app. |
| `uptime-kuma` *(optional)* | `louislam/uptime-kuma:1` | `localhost:3001` | Visual uptime monitor (only starts with `--profile monitoring`). |

### Key Concepts Used in Our File
* **`ports: ["8000:8000"]`**: Maps `port on your machine : port inside container`.
* **`volumes:`**: Creates persistent storage (`registry_data`, `uptime_kuma_data`) so data survives container restarts.
* **`profiles: ["monitoring"]`**: Keeps `uptime-kuma` optional so the default startup stays fast and light on RAM.
* **`healthcheck:`**: Periodically calls `/health` inside the `app` container so Docker knows whether the app is `healthy` or `unhealthy`.

---

## Try It Yourself

```bash
# Start registry + app in the background (-d = detached)
docker compose up -d --build

# Check running status & health
docker compose ps

# View live logs from the web app
docker compose logs -f app

# Start with optional Uptime Kuma monitoring too
docker compose --profile monitoring up -d

# Stop and remove containers (volumes stay safe)
docker compose down
```

---

## Common Beginner Questions

**Q: When should I use Docker Compose vs. Kubernetes?**
A: Use **Docker Compose** for single-machine projects, local development, testing, and learning CI/CD fundamentals. Move to **Kubernetes** (like `k3d` or `kind`) later when you need multi-server scaling, rolling updates across many nodes, or GitOps with Argo CD.

---

**Previous:** [06 — Container Registry](../06-container-registry/README.md) · **Next:** [08 — Health Checks & Uptime Kuma](../08-health-checks-and-monitoring/README.md)
