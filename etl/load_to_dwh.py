import pandas as pd
from sqlalchemy import create_engine

def load_to_postgres():
    print("Verbinde mit dem Data Warehouse...")
    # Die Verbindungsdaten zu unserer Postgres-DB (aus der docker-compose)
    engine = create_engine('postgresql+psycopg2://dwh_admin:dwh_secret@dwh-postgres:5432/retail_dwh')
    
    print("Lese saubere Parquet-Daten aus dem Silver Layer...")
    # Pandas liest automatisch alle Parquet-Dateien aus diesem Ordner
    df = pd.read_parquet("/tmp/retail_data/silver/calls/")
    
    print(f"Lade {len(df)} saubere Zeilen in die Tabelle 'clean_customers'...")
    # Schreibt den DataFrame direkt in die SQL-Datenbank
    df.to_sql('clean_customers', engine, if_exists='replace', index=False)
    
    print("Erfolgreich ins Data Warehouse geladen! 🚀")

if __name__ == "__main__":
    load_to_postgres()