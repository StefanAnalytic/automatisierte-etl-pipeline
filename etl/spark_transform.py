import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, regexp_replace, when, trim

def create_spark_session():
    return SparkSession.builder.appName("CustomerCallListCleaner").getOrCreate()

def run_transformation(spark, input_path, output_path):
    print(f"Lese Daten von: {input_path}")
    df = spark.read.csv(input_path, header=True, inferSchema=True)
    
    # 1. Müll-Spalte wegwerfen
    df = df.drop("Not_Useful_Column")
    
    # 2. Namen säubern (Regex für Punkte, Schrägstriche etc.)
    df = df.withColumn("First_Name", regexp_replace(col("First_Name"), r"[^a-zA-Z\s]", ""))
    df = df.withColumn("Last_Name", regexp_replace(col("Last_Name"), r"[^a-zA-Z\s]", ""))
    
    df = df.withColumn("First_Name", trim(col("First_Name")))
    df = df.withColumn("Last_Name", trim(col("Last_Name")))
    
    # 3. Telefonnummern säubern
    df = df.withColumn("Phone_Number", regexp_replace(col("Phone_Number"), r"[^0-9]", ""))
    
    # 4. Ja/Nein vereinheitlichen
    for column in ["Paying Customer", "Do_Not_Contact"]:
        df = df.withColumn(column,
            when(col(column) == "Y", "Yes")
            .when(col(column) == "N", "No")
            .otherwise(col(column))
        )
        
    df = df.fillna({"Do_Not_Contact": "No"})
    
    # 5. Filter: Nur Kontakt erlauben
    final_df = df.filter(col("Do_Not_Contact") == "No")

    # --- SPEICHERN ---
    
    # A: Parquet für Datenbank (Silver Layer)
    final_df.write.mode("overwrite").parquet(output_path)
    
    # B: SICHERER PFAD (Gold Layer - landet auf deinem Mac)
    # Wichtig: Dieser Pfad muss in der Funktion stehen!
    csv_output_path = "/opt/airflow/data/gold/heile_kunden_liste"
    
    final_df.coalesce(1).write \
        .mode("overwrite") \
        .option("header", "true") \
        .csv(csv_output_path)
    
    print(f"Erfolg! CSV sicher gespeichert unter: {csv_output_path}")

if __name__ == "__main__":
    spark = create_spark_session()
    run_transformation(spark, "/opt/airflow/etl/customer_calls.csv", "/tmp/retail_data/silver/calls/")