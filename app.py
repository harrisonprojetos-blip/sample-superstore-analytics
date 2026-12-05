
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
        decimal=",",
        encoding="utf-8"
    )

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace("-", "_", regex=False)
        .str.replace(" ", "_", regex=False)
    )

    colunas_numericas = [
        "row_id", "postal_code", "sales",
        "quantity", "discount", "profit"
    ]

    for coluna in colunas_numericas:
        if coluna in df.columns:
            df[coluna] = pd.to_numeric(
                df[coluna],
                errors="coerce"
            )

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        dayfirst=True,
        errors="coerce"
    )

    df["ship_date"] = pd.to_datetime(
        df["ship_date"],
        dayfirst=True,
        errors="coerce"
    )

    return df


df = carregar_dados()

# TITULO
st.title("Sample Superstore Analytics")
st.caption("Interactive Business Intelligence Dashboard")

# INDICADORES
st.write("### Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Records", f"{len(df):,}")

with col2:
    st.metric("Total Sales", f"${df['sales'].sum():,.2f}")

with col3:
    st.metric("Total Profit", f"${df['profit'].sum():,.2f}")

with col4:
    margem = df["profit"].sum() / df["sales"].sum() * 100
    st.metric("Profit Margin", f"{margem:.2f}%")

# GRAFICOS COMERCIAIS
st.divider()
st.subheader("Commercial Analysis")

col1, col2 = st.columns(2)

with col1:
    vendas_categoria = (
        df.groupby("category", as_index=False)["sales"]
        .sum()
        .sort_values("sales", ascending=False)
    )

    fig_categoria = px.bar(
        vendas_categoria,
        x="category",
        y="sales",
        title="Sales by Category",
        labels={
            "category": "Category",
            "sales": "Sales (USD)"
        },
        text_auto=".2s"
    )

    st.plotly_chart(fig_categoria, use_container_width=True)

with col2:
    vendas_regiao = (
        df.groupby("region", as_index=False)["sales"]
        .sum()
        .sort_values("sales", ascending=False)
    )

    fig_regiao = px.pie(
        vendas_regiao,
        names="region",
        values="sales",
        title="Sales Distribution by Region",
        hole=0.45
    )

    st.plotly_chart(fig_regiao, use_container_width=True)

# ANALISE DE RENTABILIDADE
st.divider()
st.subheader("Profitability Analysis")

col1, col2 = st.columns(2)

with col1:
    lucro_categoria = (
        df.groupby("category", as_index=False)["profit"]
        .sum()
        .sort_values("profit", ascending=False)
    )

    fig_lucro = px.bar(
        lucro_categoria,
        x="category",
        y="profit",
        title="Profit by Category",
        labels={
            "category": "Category",
            "profit": "Profit (USD)"
        },
        text_auto=".2s"
    )

    st.plotly_chart(fig_lucro, use_container_width=True)

with col2:
    vendas_tempo = (
        df.dropna(subset=["order_date"])
        .assign(year=lambda x: x["order_date"].dt.year)
        .groupby("year", as_index=False)["sales"]
        .sum()
    )

    fig_tempo = px.line(
        vendas_tempo,
        x="year",
        y="sales",
        markers=True,
        title="Sales Evolution by Year",
        labels={
            "year": "Year",
            "sales": "Sales (USD)"
        }
    )

    st.plotly_chart(fig_tempo, use_container_width=True)
