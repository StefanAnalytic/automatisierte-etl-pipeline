# 🚀 Retail Data Lake Pipeline

Dieses Projekt ist eine automatisierte End-to-End ETL-Pipeline (Extract, Transform, Load). Es extrahiert Kundendaten, bereinigt sie mit **Apache Spark** von "Daten-Müll" und lädt die Ergebnisse sowohl in ein **PostgreSQL Data Warehouse** als auch in einen lokalen Speicher.

## 🏗 Architektur & Workflow

Die Pipeline wird vollständig durch **Docker** orchestriert und mittels **Apache Airflow** täglich gesteuert.

1.  **Extract**: Daten werden aus Quellen (S3/Lokal) geladen (`extract_load_s3.py`).
2.  **Transform**: **PySpark** übernimmt die schwere Arbeit:
    * Entfernen von Sonderzeichen aus Namen (z.B. "Harry Potter...").
    * Formatierung von Telefonnummern.
    * Filterung: Nur Kunden, die kontaktiert werden möchten (`Do_Not_Contact == 'No'`).
3.  **Load**: 
    * Speicherung als Parquet/CSV im lokalen `data/gold/` Verzeichnis.
    * Upload in das PostgreSQL Data Warehouse (`load_to_dwh.py`).



## 📂 Projektstruktur

* `dags/`: Enthält den `retail_sales_pipeline` DAG für die Airflow-Steuerung.
* `etl/`: Die Herzstücke der Logik (Spark-Transformationen und Extraktion).
* `data/gold/`: Hier landet deine **"heile Kundenliste"** (automatisch mit deinem Mac synchronisiert).
* `sql/`: Definitionen für das Datenbank-Schema und Data Marts.
* `tests/`: Automatisierte Qualitätsprüfungen der Daten.

## 🛠 Setup & Start

### Voraussetzungen
* Docker & Docker Desktop
* Python 3.8+ (für lokale Entwicklung)

### Start der Pipeline
1. Container hochfahren:
   ```bash
   docker-compose up -d