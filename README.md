# 🛡️ Threat Intel & IP Log Analyzer Dashboard

A modern, responsive web-based log analysis application engineered for Security Operations Center (SOC) environments, Digital Forensics, and Incident Response (DFIR) workflows. It automatically parses raw web server logs, extracts IPv4 addresses, enriches them with threat intelligence (ISP & Geolocation data), and visualizes the traffic in an interactive dark-themed dashboard.

---

## ✨ Key Features

- **Automated Log Parsing:** Uses Regex patterns to extract all IPv4 addresses from standard HTTP/HTTPS log formats (`.log`, `.txt`).
- **IP Intelligence & Enrichment:** Integrates with external geolocation APIs to resolve target countries, ISPs, and host organizations.
- **SOC-Inspired Dark UI:** Clean, modern dark mode dashboard designed with Bootstrap 5, custom CSS, and interactive Chart.js visualizations.
- **Real-Time Analytics:** Visual representation of ISP distributions and top active requesting IP addresses.
- **Data Exporting:** Export parsed results into **CSV** and **JSON** formats for integration into secondary security tooling.

---

## 🛠️ Tech Stack & Architecture

- **Backend Framework:** Python 3, Flask (RESTful API), Requests
- **Frontend Framework:** HTML5, CSS3, JavaScript (ES6+), Bootstrap 5
- **Data Visualizations:** Chart.js, FontAwesome
- **Data Processing:** Python Regular Expressions (Regex), JSON Data Aggregation

---
