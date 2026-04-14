import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# conexão com banco
engine = create_engine('postgresql://postgres:1234@localhost:5432/iot_db')

def load_data(view):
    return pd.read_sql(f"SELECT * FROM {view}", engine)

st.title('Dashboard IoT')

# 1. Média de temperatura dentro e fora
df1 = load_data('avg_temp_in_out')
st.plotly_chart(
    px.bar(
        df1,
        x='ambiente',
        y='avg_temp',
        title='Comparação: Temperatura Interna vs Externa',
        text='avg_temp'
    )
)

# 2. Leituras por hora
st.header('Leituras por hora')
df2 = load_data('leituras_por_hora')
st.plotly_chart(px.line(df2, x='hora', y='contagem'))

# 3. Média por dia
st.header('Média de temperatura por dia')
df3 = load_data('media_temp_por_dia')
st.plotly_chart(px.line(df3, x='data', y='temp_media'))