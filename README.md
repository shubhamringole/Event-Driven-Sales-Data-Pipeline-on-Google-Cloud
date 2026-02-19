# 🚀 Event-Driven Sales Data Pipeline on Google Cloud

## 📌 Project Overview

This project implements an end-to-end data engineering pipeline where sales teams upload CSV files through a web portal, and the data is automatically ingested into BigQuery for analytics and reporting.

The solution simulates a real-world multi-country retail scenario.

---

## 🏗️ Architecture

Shop Manager → Flask Web App → GCS Bucket → Cloud Function → BigQuery → Looker Studio

---

## 🛠️ Tech Stack

* Python
* Flask
* Google Cloud Storage
* Cloud Functions (Gen2)
* BigQuery
* Looker Studio
* VS Code

---

## 🔥 Key Features

* Event-driven ingestion pipeline
* Automatic schema detection
* Handles 100k+ records efficiently
* Country-level data isolation using views
* Interactive dashboard in Looker Studio
* Cost-effective serverless design

---

## 📂 Project Structure

| Folder          | Description                |
| --------------- | -------------------------- |
| app/            | Flask upload portal        |
| cloud_function/ | BigQuery ingestion logic   |
| architecture/   | Solution diagram           |
| screenshots/    | Dashboard & pipeline proof |

---

## 🚀 How It Works

1. Shop managers upload CSV via Flask portal
2. File lands in GCS bucket
3. Cloud Function auto-triggers
4. Data loads into BigQuery
5. Views created for country-level access
6. Looker Studio dashboard visualizes results

---

## 📊 Sample Results

* USA: 291 orders
* UK: 2,533 orders
* India: 100k+ orders processed successfully

---

## 📸 Screenshots

(Add your images here)

---

## 👨‍💻 Author

**Shubham Ingole**
Data Analyst | Aspiring Data Engineer
