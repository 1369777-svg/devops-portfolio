# Monitoring & Alerting Stack (Prometheus + Grafana + Telegram)

An educational project demonstrating server metrics collection, visualization, and alerting setup with notifications sent to Telegram.

🇷🇺 [Читать на русском](README.md)

## 🎯 Problem
Without monitoring, we are blind to what is happening on the server. If memory runs out or the CPU is overloaded, we only find out when the website goes down.

## 💡 Solution
A monitoring stack is deployed using Docker Compose:
- **Prometheus** collects metrics.
- **Node Exporter** exposes operating system metrics (CPU, RAM, Disk).
- **Grafana** visualizes data on a dashboard and evaluates thresholds.
- When CPU usage exceeds **70%** for 1 minute, Grafana sends an alert to **Telegram**.

## 🛠 Tech Stack
- **Monitoring:** Prometheus, Node Exporter
- **Visualization:** Grafana
- **Alerting:** Telegram Bot API
- **Orchestration:** Docker Compose

## 🚀 How to Reproduce
1. Start the containers: `docker compose up -d`
2. Configure the data source in Grafana (`http://prometheus:9090`).
3. Import the Node Exporter Full dashboard (ID: `1860`).
4. Create a Contact point (Telegram) in Grafana.
5. Create an Alert rule with the following PromQL query:
   `100 - (avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[1m])) * 100)`
6. Set the threshold: `IS ABOVE 70`.
7. **Test:** Run `docker run -d --name stress-test polinux/stress stress --cpu 2 --timeout 300s`.
8. Verify that a Telegram message with the peak CPU value is received.

## 📸 Evidence

### 1. Grafana Dashboard (CPU Spike)
![Grafana Dashboard](screenshots/loaded%20screenshot.png)

### 2. Alert Rule Firing
![Alert Rule Firing](screenshots/firing%20screenshot.png)

### 3. Telegram Notifications (Firing & Resolved)
![Telegram Firing](screenshots/tg%20firing%20message.png)
![Telegram Resolved](screenshots/tg%20resolve%20message.png)
![Telegram Resolved](screenshots/tg%20resolve%20message.png)
