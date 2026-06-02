import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from extract import extract_estados 
from transform import create_silver, creat_gold
from load import save_bronze, save_to_postgres

def create_spark_session():
    spark = SparkSession.builder \
        .master("local[1]") \
        .appName("countries") \
        .config("spark.python.worker.reuse", "false") \
        .config("spark.driver.host", "127.0.0.1") \
        .config("spark.driver.bindAddress", "127.0.0.1") \
        .config("spark.jars.packages", "org.postgresql:postgresql:42.7.3") \
        .getOrCreate()

    return spark

def main():
    print("Iniciando Sessão Spark...")
    spark = create_spark_session()

    print("Buscando Dados Da Api....")
    data=extract_estados()

    print("Salvando a camada bronze..")
    save_bronze(data)

    df_silver = create_silver(spark, data)
    df_silver.show()

    print("Transformando a camada Gold...")

    df_gold=creat_gold(df_silver)
    df_gold.show()
    
    print("Salvando camada Silver no Banco...")
    save_to_postgres(df_silver,"silver_estado")

    print("Salvado camada Gold no Banco ...")
    save_to_postgres(df_gold,"gold_estado")
    spark.stop()

if __name__ == "__main__":
    main()