# DevOps Portfolio: Three Core Projects

🌐 **Live Portfolio:** [https://1369777-svg.github.io/devops-portfolio/](https://1369777-svg.github.io/devops-portfolio/)

This repository contains three educational projects demonstrating key DevOps practices: CI/CD with automated rollback, Monitoring & Alerting, and Infrastructure as Code (Configuration Drift Detection).

🇷🇺 [Читать на русском](README.md)

## 📂 Project Structure

### 1. [CI/CD with Automated Rollback](01-rollback/)
**Stack:** Docker, GitHub Actions, Python (Flask)
**Description:** A CI/CD pipeline that builds a Docker image, deploys it, and performs a health check. If the check fails, it automatically rolls back to the previous working version.

### 2. [Monitoring & Alerting](02-monitoring/)
**Stack:** Prometheus, Grafana, Node Exporter, Telegram Bot API
**Description:** A monitoring stack that collects server metrics (CPU, RAM, Disk), visualizes them in Grafana, and sends alerts to Telegram when CPU usage exceeds 70%.

### 3. [Infrastructure as Code: Configuration Drift Detection](03-ansible/)
**Stack:** Ansible, Docker
**Description:** An Ansible playbook that ensures a required Docker container is running. If the container is manually removed (configuration drift), Ansible automatically detects and remediates it.

## 🛠 General Tech Stack
- **Containerization:** Docker, Docker Compose
- **CI/CD:** GitHub Actions
- **Monitoring:** Prometheus, Grafana
- **Configuration Management:** Ansible
- **Languages:** Python, Bash, YAML
- **OS:** Ubuntu Linux

## 🚀 How to Use
Each project folder contains its own `README.md` with detailed instructions on how to run and test it.

---

## 🧠 How It Works (Engineering Explanation for Beginners)

### 1. CI/CD with Automated Rollback
**Goal:** automate releases so that if a new version fails, the system automatically returns to the previous working version.

**How it works:**
- A developer pushes code to the `main` branch.
- GitHub Actions (self-hosted runner) builds a Docker image tagged with the commit SHA and pushes it to Docker Hub.
- On the server, the image is started via `docker compose up -d`.
- A health check is performed: `curl -f http://localhost:5000/health`.
- If the health check succeeds, the current tag is written to `.last_good`.
- If the health check fails, the `Rollback` step reads `.last_good`, sets the previous working tag in `.env`, and restarts the container.

**Result:** even if the new version is broken, the service keeps running on the previous version.

### 2. Monitoring & Alerting
**Goal:** observe server state and learn about problems before users report them.

**How it works:**
- **Prometheus** periodically scrapes metrics from **Node Exporter** (CPU, RAM, disk, network).
- **Grafana** connects to Prometheus as a data source and visualizes metrics on a dashboard.
- An Alert rule is created with a PromQL query that calculates CPU usage percentage.
- When usage exceeds the threshold (e.g., > 70%) for a configured duration, Grafana moves the rule to `Firing`.
- Through a Contact point and Notification policy, the alert is sent to **Telegram**.

**Result:** the system detects overload and sends a notification automatically.

### 3. Infrastructure as Code: Configuration Drift Detection
**Goal:** describe the desired server state in code and automatically bring the system to it.

**How it works:**
- An Ansible playbook defines tasks: ensure `/opt/myapp` exists, check whether container `myapp-app-1` is running, and start it if missing.
- If the container is removed manually, **configuration drift** occurs — actual state differs from the state described in code.
- Re-running the playbook detects the missing container (`changed` status) and automatically starts it via `docker compose up -d`.

**Result:** the server returns to the state described in code without manual intervention.
