
import streamlit as st
import pandas as pd
import plotly.express as px

# CONFIGURACAO DA PAGINA
st.set_page_config(
    page_title="Sample Superstore Analytics",
    page_icon="📊",
    layout="wide"
)

# CARREGAMENTO E TRATAMENTO DOS DADOS
@st.cache_data
def carregar_dados():
    df = pd.read_csv(
        "data/sample_superstore.csv",
        sep=";",
        encoding="utf-8"
    )

    # Padronizacao dos nomes das colunas
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace("-", "_", regex=False)
        .str.replace(" ", "_", regex=False)
    )

    # Conversao dos campos de data
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    df["ship_date"] = pd.to_datetime(
        df["ship_date"],
        errors="coerce"
    )

    return df

df = carregar_dados()

# TITULO
st.title("Sample Superstore Analytics")
st.caption("Interactive Business Intelligence Dashboard")

# INDICADORES INICIAIS
st.write("### Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Records", f"{len(df):,}")

with col2:
    st.metric("Total Sales", f"${df['sales'].sum():,.2f}")

with col3:
    st.metric("Total Profit", f"${df['profit'].sum():,.2f}")
