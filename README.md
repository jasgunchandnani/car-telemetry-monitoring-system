
# 🚗 Car Telemetry Monitoring System

A lightweight real-time car firmware monitoring dashboard built using **Django + HTMX**.

This system simulates telemetry monitoring for connected vehicles and dynamically displays firmware update statuses with automatic polling.

---

## 📌 Project Overview

This project demonstrates:

* Real-time UI updates using **HTMX**
* REST-style API endpoint in Django
* Backend–Frontend integration
* Periodic polling without page reload
* Clean dashboard UI for monitoring vehicle firmware status

The dashboard automatically checks for firmware update status every **5 seconds**.

---

## 🏗️ Tech Stack

* **Backend:** Django 6
* **Frontend:** HTML + HTMX
* **Database:** SQLite (default Django DB)
* **API Testing:** Browser / Curl / Postman
* **Environment:** Python 3.13 (Virtual Environment)

---

## 📂 Project Structure

```
car-telemetry-monitoring-system/
│
├── core/                  # Main app (models, views, APIs)
├── config/                # Django project settings
├── templates/
│   └── dashboard/
│       └── index.html     # Dashboard UI
│
├── screenshots/           # Project screenshots
├── db.sqlite3
├── manage.py
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone / Open Project

Place the project inside your `Downloads` folder (or any preferred location).

```
cd ~/Downloads/car-telemetry-monitoring-system
```

---

### 2️⃣ Create & Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install django
```

---

### 4️⃣ Apply Migrations

```bash
python manage.py migrate
```

---

### 5️⃣ Run Server

If port 8000 is free:

```bash
python manage.py runserver
```

If port is busy:

```bash
python manage.py runserver 8001
```

---

### 6️⃣ Open Dashboard

Open in browser:

```
http://127.0.0.1:8001/
```

---

## 📊 Dashboard Features

* Displays:

  * VIN number
  * Firmware version
  * Update status
* Status badges:

  * 🔴 Critical
  * 🟢 Normal
* Auto refresh every 5 seconds (via HTMX polling)
* Manual refresh button
* Clean modern UI

---

## 🔌 API Endpoint

### Get Update Status for a Vehicle

```
GET /api/updates/<VIN>/
```

### Example:

```
http://127.0.0.1:8001/api/updates/123ABC/
```

### Sample JSON Response

```json
{
  "update_type": "critical",
  "version": "v2.0",
  "last_checked": "2026-02-11T14:54:28.275071Z"
}
```

---

## 🧪 API Testing

### Option 1: Browser

Simply open the endpoint URL.

### Option 2: Terminal 

```bash
curl http://127.0.0.1:8001/api/updates/123ABC/
```

### Option 3: Postman

* Method: GET
* URL: `http://127.0.0.1:8001/api/updates/123ABC/`
* Click Send

---

## 🔄 How Real-Time Updates Work

* Each table row uses HTMX:

  ```
  hx-get="/api/updates/{{ car.vin }}/"
  hx-trigger="every 5s"
  hx-swap="outerHTML"
  ```
* Every 5 seconds:

  * HTMX calls backend API
  * Backend returns updated status
  * Only that row is replaced
* No full page reload

This demonstrates lightweight real-time UI updates without using WebSockets.

---

## 📸 Screenshots

### Dashboard Preview

![Dashboard](screenshots/car_tele_dashboard.png)

---

## 🎯 Key Learning Outcomes

* Built REST-style endpoints in Django
* Implemented polling using HTMX
* Understood backend–frontend interaction
* Designed clean monitoring dashboard UI
* Practiced API testing and debugging

---

## 🚀 Possible Improvements

* Add authentication (Admin / Fleet Manager)
* Add WebSocket support for true real-time updates
* Deploy to cloud (AWS / Render / Railway)
* Add filtering and sorting
* Add vehicle analytics page

