import pandas as pd
from sqlalchemy import create_engine

# conexão com o banco
engine = create_engine('postgresql://postgres:1234@localhost:5432/iot_db')

# ler o CSV (ajuste o caminho se necessário)
df = pd.read_csv('data/IOT-temp.csv')

# ver as colunas (importante)
print(df.columns)

# enviar para o banco
df.to_sql('temperature_readings', engine, if_exists='replace', index=False)

print("Dados enviados com sucesso!")