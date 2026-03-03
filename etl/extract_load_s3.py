import pandas as pd
import numpy as np
import datetime
import os

def extract_mock_data_to_local_bronze(output_path: str):
    """Simuliert den API-Download und speichert rohe CSV-Daten (Bronze)."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Mock Data für Retail
    data = {
        'order_id': [f'ORD-{i}' for i in range(1000, 1010)],
        'customer_id': [f'CUST-{np.random.randint(1, 5)}' for _ in range(10)],
        'product_id': [f'PROD-{np.random.randint(10, 15)}' for _ in range(10)],
        'order_date': [datetime.date.today().strftime('%Y-%m-%d')] * 10,
        'quantity': np.random.randint(1, 5, size=10),
        'price': np.random.uniform(10.0, 150.0, size=10).round(2)
    }
    
    # Füge absichtlich Duplikate und Nulls ein (für den ETL-Test)
    df = pd.DataFrame(data)
    df.loc[2, 'customer_id'] = None
    df = pd.concat([df, df.iloc[[0]]], ignore_index=True) 
    
    df.to_csv(output_path, index=False)
    print(f"Raw data written to {output_path}")

if __name__ == "__main__":
    extract_mock_data_to_local_bronze("/tmp/retail_data/bronze/sales_raw.csv")