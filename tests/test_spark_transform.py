import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, regexp_replace, when, trim

def create_spark_session():
    return SparkSession.builder.appName("CustomerCallListCleaner").getOrCreate()

def run_transformation(spark, input_path, output_path):
    print("Starte Transformation...")
    df = spark.read.csv(input_path, header=True, inferSchema=True)
    
    # 1. Spalten säubern
    df = df.drop("Not_Useful_Column")
    
    # 2. Namen HEILEN (Regex entfernt ALLES außer Buchstaben und Leerzeichen)
    # Das löscht die Punkte bei Harry Potter garantiert!
    df = df.withColumn("First_Name", regexp_replace(col("First_Name"), r"[^a-zA-Z\s]", ""))
    df = df.withColumn("Last_Name", regexp_replace(col("Last_Name"), r"[^a-zA-Z\s]", ""))
    
    df = df.withColumn("First_Name", trim(col("First_Name")))
    df = df.withColumn("Last_Name", trim(col("Last_Name")))
    
    # 3. Restliche Logik
    df = df.withColumn("Phone_Number", regexp_replace(col("Phone_Number"), r"[^0-9]", ""))
    for column in ["Paying Customer", "Do_Not_Contact"]:
        df = df.withColumn(column, when(col(column) == "Y", "Yes").when(col(column) == "N", "No").otherwise(col(column)))
    
    df = df.fillna({"Do_Not_Contact": "No"})
    final_df = df.filter(col("Do_Not_Contact") == "No")

    # Speicherpfade
    csv_output_path = "/tmp/retail_data/gold/heile_kunden_liste"
    
    # Als Parquet (für DB) und als CSV (für dich) speichern
    final_df.write.mode("overwrite").parquet(output_path)
    final_df.coalesce(1).write.mode("overwrite").option("header", "true").csv(csv_output_path)
    print(f"Erfolg! CSV gespeichert in: {csv_output_path}")

if __name__ == "__main__":
    spark = create_spark_session()
    run_transformation(spark, "/opt/airflow/etl/customer_calls.csv", "/tmp/retail_data/silver/calls/")