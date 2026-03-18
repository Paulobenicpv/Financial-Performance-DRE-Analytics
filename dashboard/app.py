import streamlit as st
from src.etl.extract import extract_sales_data
from src.etl.transform import transform_sales_data
from src.dre.dre_engine import generate_dre
from src.analytics.performance import product_performance

df = extract_sales_data("data/raw/vendas.csv")
df = transform_sales_data(df)
dre = generate_dre(df)
perf = product_performance(df)

st.title("Financial Performance Dashboard")
st.subheader("DRE")
st.write(dre)

st.subheader("Performance por Produto")
st.bar_chart(perf["lucro_total"])