<div align="center">

# 🚀 Retail Data Lake Pipeline

[![Apache Spark](https://img.shields.io/badge/Data_Processing-Apache_Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)](https://spark.apache.org/)
[![Apache Airflow](https://img.shields.io/badge/Orchestration-Apache_Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white)](https://airflow.apache.org/)
[![PostgreSQL](https://img.shields.io/badge/Data_Warehouse-PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Infrastructure-Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

**Automatisierte End-to-End ETL-Pipeline (Extract, Transform, Load) für Retail-Daten.**

*Extrahiert Kundendaten, bereinigt sie mittels verteiltem Rechnen (Apache Spark) von Inkonsistenzen und lädt die Ergebnisse nahtlos in ein PostgreSQL Data Warehouse sowie in einen lokalen Speicher.*

---
</div>

## 🏗️ Architektur & ETL-Workflow

Die Pipeline wird vollständig durch **Docker** orchestriert und mittels **Apache Airflow** automatisiert gesteuert (z.B. für Daily Batches):

| ETL-Phase | Eingesetzte Technologie & Logik |
| :--- | :--- |
| **📥 1. Extract** | `extract_load_s3.py`: Zieht die unstrukturierten Rohdaten zuverlässig aus diversen Quellen (S3 Bucket oder lokales Dateisystem). |
| **🧹 2. Transform** | **PySpark** übernimmt das Heavy-Lifting beim Data Cleansing:<br>• Bereinigung von Sonderzeichen (z. B. *"Harry Potter..."*).<br>• Standardisierung und Formatierung von Telefonnummern.<br>• Filter-Logik: Isoliert DSGVO-konform nur Kunden, die kontaktiert werden möchten (`Do_Not_Contact == 'No'`). |
| **💾 3. Load** | Speicherung als hochperformantes `Parquet/CSV` im lokalen `data/gold/` Verzeichnis sowie automatischer Upload in das **PostgreSQL Data Warehouse** via `load_to_dwh.py`. |

---

## 📂 Projektstruktur & Komponenten

Eine saubere Trennung der Verantwortlichkeiten nach Data Engineering Best Practices:

* 📁 **`dags/`** — Enthält den `retail_sales_pipeline` DAG für die Airflow-Steuerung.
* 📁 **`etl/`** — Das Herzstück der Logik (Spark-Transformationen und Extraktion).
* 📁 **`data/gold/`** — Die finale "Single Source of Truth". Hier landet die komplett geheilte Kundenliste (wird automatisch mit dem Mac/Host-System synchronisiert).
* 📁 **`sql/`** — Definitionen für das Datenbank-Schema und die entsprechenden Data Marts.
* 📁 **`tests/`** — Automatisierte Qualitätsprüfungen zur Absicherung der Datenintegrität vor dem Load.

---

## 🚀 Quick Start (Lokales Setup)

<details>
<summary><b>🛠️ Installation & Ausführung (Hier klicken zum Aufklappen)</b></summary>

### Voraussetzungen
Stelle sicher, dass die folgenden Komponenten auf deinem System installiert sind:
* **Docker & Docker Desktop**
* **Python 3.8+** (für die lokale Entwicklung)

### Pipeline starten
Das gesamte System wird bequem über Docker Compose orchestriert. Container hochfahren und alle Dienste (Airflow, Postgres, Spark) im Hintergrund starten:

```bash
docker-compose up -d
