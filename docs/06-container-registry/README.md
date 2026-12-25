# 06 — Container Registry (`registry:2` & `ghcr.io`)

**Files in this repository:**
* Local offline registry: [`docker-compose.yml`](../../docker-compose.yml) (`registry` service on port `5000`)
* Cloud registry publishing: [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) (`publish-ghcr` job)

---

## What Is It?

A **container registry** is like a **warehouse (or app store) for Docker images**.

When your CI pipeline finishes building, testing, and scanning a Docker image, it needs a central place to store that finished image so that servers (or your local Docker Compose) can download and run it.

This project uses **two** 100% free registries:
1. **Local Registry (`registry:2` at `localhost:5000`):** Runs inside a container on your own machine for completely offline practice—no account, no login, no internet needed to push or pull.
2. **GitHub Container Registry (`ghcr.io`):** Free cloud registry built into GitHub. When you push to `main` on GitHub, Actions uploads your image there automatically.

### Real-World Analogy
Think of **GitHub (Git)** as where you store the *source code* (recipe ingredients), and a **Container Registry** as where you store the *finished boxed meals* (Docker images) ready to be picked up and served.

---

## Why Is It Important to the CI/CD Workflow?

1. **Build once, run everywhere:** You don't rebuild the app separately on every server. CI builds and tests the image **once**, stores it in the registry, and deployments pull that exact verified image.
2. **Version history & easy rollbacks:** You can tag images (`1.0.0`, `1.0.1`, or a Git commit SHA). If a new release misbehaves, you can instantly pull the previous working tag!
3. **Decouples CI from CD:** Your deployment environment doesn't need source code, compilers, or test tools—it only needs access to pull the image from the registry.

---

## How It Is Configured Here

### Local Offline Registry (`docker-compose.yml`)
```yaml
registry:
  image: registry:2
  container_name: local-registry
  ports:
    - "5000:5000"
  volumes:
    - registry_data:/var/lib/registry
  restart: unless-stopped
```
* `ports: "5000:5000"`: Makes the registry reachable at `localhost:5000`.
* `volumes: registry_data:/var/lib/registry`: Keeps your pushed images saved even if you restart or stop the registry container.

### Understanding Image Tags
In `localhost:5000/personal-finance:latest`:
* `localhost:5000` → **Registry address** (where it lives)
* `personal-finance` → **Repository / app name**
* `latest` → **Tag / version**

---

## Try It Yourself

```bash
# 1. Start the local registry
docker compose up -d registry

# 2. Push your built image into it
docker push localhost:5000/personal-finance:latest

# 3. Ask the registry what images it currently holds
curl http://localhost:5000/v2/_catalog
```

Expected output:
```json
{"repositories":["personal-finance"]}
```

---

## Common Beginner Questions

**Q: Do I need to log into Docker Desktop to use `localhost:5000` or `ghcr.io`?**
A: **No!** `localhost:5000` requires no login at all. And for `ghcr.io`, GitHub Actions automatically logs in inside the cloud using its built-in `${{ secrets.GITHUB_TOKEN }}`.

---

**Previous:** [05 — Trivy (Security Scanning)](../05-trivy-security-scan/README.md) · **Next:** [07 — Docker Compose](../07-docker-compose/README.md)
