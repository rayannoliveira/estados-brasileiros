from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count


def create_silver(spark, data):

    df_silver = spark.createDataFrame([
        (
            estado["id"],
            estado["sigla"],
            estado["nome"],
            estado["regiao"]["id"],
            estado["regiao"]["sigla"],
            estado["regiao"]["nome"]
        )
        for estado in data
    ],
    [
        "estado_id",
        "uf",
        "estado",
        "regiao_id",
        "regiao_sigla",
        "regiao"
    ])

    return df_silver

def creat_gold(df_silver):
    gold_df = df_silver.groupBy("regiao").agg(count("*").alias("qtd_estados"))
    return gold_df
    
