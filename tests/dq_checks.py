import psycopg2
import sys

def check_nulls_in_pk():
    """Prüft, ob in der Gold-Tabelle Null-Werte im Primary Key gelandet sind."""
    try:
        # Dummy-Verbindung (in Prod über Airflow Hooks)
        conn = psycopg2.connect("dbname=retail_dwh user=dwh_admin password=dwh_secret host=localhost port=5433")
        cur = conn.cursor()
        
        cur.execute("SELECT COUNT(*) FROM fct_sales WHERE order_id IS NULL;")
        null_count = cur.fetchone()[0]
        
        assert null_count == 0, f"DATA QUALITY ERROR: Found {null_count} nulls in fct_sales.order_id!"
        print("Data Quality Check Passed: No nulls in Primary Key.")
        
    except Exception as e:
        print(f"DQ Check failed or DB not reachable: {e}")
        sys.exit(1)
        
if __name__ == "__main__":
    check_nulls_in_pk()