# Стек мониторинга и алертинга (Prometheus + Grafana + Telegram)

Учебный проект, демонстрирующий настройку сбора метрик сервера, их визуализацию и настройку системы оповещений (Alerting) с отправкой уведомлений в Telegram.

🇬🇧 [Read in English](README_EN.md)

## 🎯 Проблема
Без мониторинга мы не знаем, что происходит на сервере. Если заканчивается память или процессор перегружен, мы узнаем об этом только когда сайт упадет.

## 💡 Решение
Развернут стек мониторинга:
- **Prometheus** собирает метрики.
- **Node Exporter** отдает метрики операционной системы (CPU, RAM, диск).
- **Grafana** визуализирует данные на дашборде и отслеживает пороговые значения.
- При превышении нагрузки на CPU > 70% в течение 1 минуты, Grafana отправляет сообщение в **Telegram**.

## 🛠 Стек
- **Мониторинг:** Prometheus, Node Exporter
- **Визуализация:** Grafana
- **Оповещения:** Telegram Bot API
- **Оркестрация:** Docker Compose

## 🚀 Как воспроизвести
1. Запустить контейнеры: `docker compose up -d`
2. Настроить источник данных в Grafana (`http://prometheus:9090`).
3. Импортировать дашборд Node Exporter (ID: `1860`).
4. Создать Contact point (Telegram) в Grafana.
5. Создать Alert rule с запросом:
   `100 - (avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[1m])) * 100)`
6. Установить порог: `IS ABOVE 70`.
7. **Тест:** запустить `docker run -d --name stress-test polinux/stress stress --cpu 2 --timeout 300s`.
8. Убедиться, что в Telegram пришло сообщение с пиковым значением CPU.

## 📸 Доказательства работы

### 1. Дашборд Grafana (Пик нагрузки на CPU)
![Дашборд](screenshots/loaded%20screenshot.png)

### 2. Правило алерта в состоянии Firing
![Алерт](screenshots/firing%20screenshot.png)

### 3. Уведомления в Telegram (Авария и Восстановление)
![Telegram](screenshots/tg%20firing%20message.png)
![Telegram](screenshots/tg%20resolve%20message.png)
