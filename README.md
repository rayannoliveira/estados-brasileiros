# 🇧🇷 Projeto PySpark - Estados Brasileiros

Este projeto consome dados da API pública do IBGE sobre os estados brasileiros e processa as informações utilizando PySpark, seguindo a arquitetura Medalhão (Bronze, Silver e Gold).

---

# 📌 Objetivo

O objetivo deste projeto é:

- Consumir dados da API do IBGE;
- Armazenar o JSON bruto na camada Bronze;
- Transformar os dados em formato tabular na camada Silver;
- Gerar uma visão analítica na camada Gold mostrando a quantidade de estados por região.

---

# 🌐 Fonte dos Dados

API utilizada:

https://servicodados.ibge.gov.br/api/v1/localidades/estados

Informações retornadas:

- ID do estado
- Sigla (UF)
- Nome do estado
- ID da região
- Sigla da região
- Nome da região

---

# 🏗️ Arquitetura Medalhão

## Bronze

Camada responsável por armazenar os dados brutos exatamente como retornados pela API.

Exemplo:

```text
data/bronze_estado/estados.json
```

Nenhuma transformação é realizada nesta etapa.

---

## Silver

Camada responsável pela estruturação dos dados.

### Colunas criadas

| Coluna | Descrição |
|----------|----------|
| estado_id | ID do estado |
| uf | Sigla da UF |
| estado | Nome do estado |
| regiao_id | ID da região |
| regiao_sigla | Sigla da região |
| regiao | Nome da região |

### Função

```python
create_silver(spark, data)
```

---

## Gold

Camada analítica utilizada para gerar indicadores.

Neste projeto foi criada uma agregação para contar quantos estados existem em cada região.

### Função

```python
create_gold(df_silver)
```

### Resultado

| Região | Quantidade de Estados |
|----------|----------|
| Norte | 7 |
| Nordeste | 9 |
| Centro-Oeste | 4 |
| Sudeste | 4 |
| Sul | 3 |

---

# 📂 Estrutura do Projeto

```text
estados-brasileiros/
│
├── dags/
│   └── estados_ibge_dag.py
│
├── data/
│   └── bronze_estado/
│       └── estados.json
│
├── src/
│   ├── extract.py
│   ├── load.py
│   ├── transform.py
│   └── pipeline.py
│
├── docker-compose.yml
├── Dockerfile.airflow
├── requirements.txt
└── README.md
```

---

# 🔄 Fluxo do Pipeline

```text
1. Criar Spark Session
        ↓
2. Consumir API do IBGE
        ↓
3. Salvar JSON na Bronze
        ↓
4. Criar DataFrame Silver
        ↓
5. Criar agregação Gold
        ↓
6. Exibir resultados
```

---

# 🧠 Transformações

## Camada Silver

```python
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
```

---

## Camada Gold

```python
from pyspark.sql.functions import count

def create_gold(df_silver):

    gold_df = (
        df_silver
        .groupBy("regiao")
        .agg(
            count("*").alias("qtd_estados")
        )
    )

    return gold_df
```

---

# 🚀 Como Executar

## 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
cd estados-brasileiros
```

## 2. Criar ambiente virtual

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 4. Executar o pipeline

```bash
python src/pipeline.py
```

---

# 📦 Dependências

```text
pyspark
requests
apache-airflow
```

---

# 📊 Exemplo de Saída

```text
+------------+-----------+
|regiao      |qtd_estados|
+------------+-----------+
|Norte       |7          |
|Nordeste    |9          |
|Centro-Oeste|4          |
|Sudeste     |4          |
|Sul         |3          |
+------------+-----------+
```

---

# 🛠️ Tecnologias Utilizadas

- Python
- PySpark
- Apache Airflow
- Docker
- API IBGE
- Arquitetura Medalhão

---

# 📚 Conceitos Aplicados

- Extração de dados via API REST
- Processamento distribuído com PySpark
- DataFrames Spark
- Transformações ETL
- Arquitetura Medalhão
- Orquestração com Airflow
- Persistência de dados em JSON

---

# 👩‍💻 Autor

**Rayanne Oliveira**

Data Engineer | PySpark | GCP | Airflow | BigQuery