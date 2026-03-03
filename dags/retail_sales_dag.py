
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'retail_sales_pipeline',
    default_args=default_args,
    description='Tägliche Reinigung und Sicherung',
    schedule_interval='@daily',
    catchup=False
)

# Task 1: Extraktion (Korrigierter Pfad im Container)
extract_task = BashOperator(
    task_id='extract',
    bash_command='python /opt/airflow/etl/extract_load_s3.py',
    dag=dag,
)

# Task 2: Spark Transformation
transform_task = BashOperator(
    task_id='spark_transformation',
    bash_command='python /opt/airflow/etl/spark_transform.py',
    dag=dag,
)

# Task 3: In Data Warehouse laden
load_task = BashOperator(
    task_id='load_to_dwh',
    bash_command='python /opt/airflow/etl/load_to_dwh.py',
    dag=dag,
)

# Reihenfolge festlegen
extract_task >> transform_task >> load_task