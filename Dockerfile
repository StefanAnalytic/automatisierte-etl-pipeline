# Wir starten mit dem originalen Airflow-Image
FROM apache/airflow:2.7.1

# Wir wechseln zum Root-User (Admin), um Java zu installieren
USER root

# Java (OpenJDK) installieren
RUN apt-get update \
  && apt-get install -y --no-install-recommends \
         openjdk-11-jre-headless \
  && apt-get autoremove -yqq --purge \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*

# Wir wechseln zurück zum Airflow-User für Python-Pakete
USER airflow

# PySpark installieren
RUN pip install --no-cache-dir pyspark==3.4.1