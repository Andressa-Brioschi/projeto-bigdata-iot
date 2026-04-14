# Pipeline de Dados com IoT

## Descrição

Este projeto implementa um pipeline de dados utilizando dados de sensores IoT de temperatura.

Os dados são extraídos de um arquivo CSV, processados com Python, armazenados em um banco PostgreSQL utilizando Docker e visualizados em um dashboard interativo com Streamlit.

---

## Tecnologias utilizadas

* Python
* PostgreSQL
* Docker
* Pandas
* SQLAlchemy
* Streamlit
* Plotly

---

## Como executar o projeto

### 1. Subir o banco de dados

```bash
docker-compose up -d
```

### 2. Inserir os dados

```bash
python ingestao.py
```

### 3. Executar o dashboard

```bash
streamlit run dashboard.py
```

---

## Views SQL

### 1. Média de temperatura por ambiente (in/out)

Analisa a diferença de temperatura interna e externa.

### 2. Leituras por hora

Mostra a distribuição das leituras ao longo do dia.

### 3. Média de temperatura por dia

Permite analisar tendências diárias de temperatura.

---

## Insights

* A temperatura interna tende a ser mais estável que a externa.
* A variação de temperatura ocorre principalmente em determinados horários do dia.
* É possível identificar padrões de aquecimento e resfriamento ao longo dos dias.


