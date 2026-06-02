import os
import json


def save_bronze(data):
    os.makedirs("data/bronze/estado", exist_ok=True)

    with open(
        "data/bronze/estado/estados.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

def save_to_postgres(df, table_name):
    jdbc_url = os.getenv(
        "POSTGRES_JDBC_URL",
        "jdbc:postgresql://localhost:5433/estado_db?sslmode=disable"
    )

    connection_properties = {
        "user": os.getenv("POSTGRES_USER", "admin"),
        "password": os.getenv("POSTGRES_PASSWORD", "123456"),
        "driver": "org.postgresql.Driver"
    }

    df.write.mode("overwrite").jdbc(
        url=jdbc_url,
        table=table_name,
        properties=connection_properties
    )