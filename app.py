
import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# CONFIGURACAO
# =====================================================

st.set_page_config(
    page_title="Sample Superstore Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# ESTILO VISUAL
# =====================================================

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stMetric"] {
        background-color: rgba(100, 116, 139, 0.10);
        border: 1px solid rgba(148, 163, 184, 0.20);
        padding: 18px;
        border-radius: 12px;
    }

    h1, h2, h3 {
        letter-spacing: -0.5px;
    }

    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(148, 163, 184, 0.20);
    }

    .subtitle {
        color: #94A3B8;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# =====================================================
# CARREGAMENTO DOS DADOS
# =====================================================

@st.cache_data
def carregar_dados():

    df = pd.read_csv(
        "data/sample_superstore.csv",
        sep=";",
        decimal=",",
        encoding="utf-8"
    )

    # Padronizacao dos nomes
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace("-", "_", regex=False)
        .str.replace(" ", "_", regex=False)
    )

    # Conversao numerica
    colunas_numericas = [
        "row_id",
        "postal_code",
        "sales",
        "quantity",
        "discount",
        "profit"
    ]

    for coluna in colunas_numericas:
        if coluna in df.columns:
            df[coluna] = pd.to_numeric(
                df[coluna],
                errors="coerce"
            )

    # Conversao de datas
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

# =====================================================
# VALIDACAO DA BASE
# =====================================================

colunas_obrigatorias = [
    "order_id",
    "customer_id",
    "product_id",
    "product_name",
    "category",
    "sub_category",
    "region",
    "segment",
    "sales",
    "profit",
    "quantity",
    "discount",
    "order_date"
]

colunas_ausentes = [
    coluna for coluna in colunas_obrigatorias
    if coluna not in df.columns
]

if colunas_ausentes:
    st.error(
        "Colunas ausentes na base: "
        + ", ".join(colunas_ausentes)
    )
    st.stop()

df = df.dropna(subset=["order_date"])

df["year"] = df["order_date"].dt.year
df["month"] = df["order_date"].dt.month
df["month_year"] = df["order_date"].dt.to_period("M").astype(str)

# =====================================================
# FUNCOES AUXILIARES
# =====================================================

def moeda(valor):
    return f"${valor:,.2f}"


def margem_lucro(data):
    vendas = data["sales"].sum()

    if vendas == 0:
        return 0

    return data["profit"].sum() / vendas * 100


def grafico(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Arial", size=12),
        margin=dict(l=20, r=20, t=55, b=20),
        legend_title_text=""
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =====================================================
# SIDEBAR E FILTROS
# =====================================================

st.sidebar.title("SUPERSTORE")
st.sidebar.caption("Business Intelligence Dashboard")

st.sidebar.divider()

pagina = st.sidebar.selectbox(
    "Navigation",
    [
        "Overview",
        "Commercial Analysis",
        "Profitability Analysis"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Data Filters")

anos = sorted(df["year"].dropna().unique().tolist())
regioes = sorted(df["region"].dropna().unique().tolist())
categorias = sorted(df["category"].dropna().unique().tolist())
segmentos = sorted(df["segment"].dropna().unique().tolist())

anos_selecionados = st.sidebar.multiselect(
    "Year",
    anos,
    default=anos
)

regioes_selecionadas = st.sidebar.multiselect(
    "Region",
    regioes,
    default=regioes
)

categorias_selecionadas = st.sidebar.multiselect(
    "Category",
    categorias,
    default=categorias
)

segmentos_selecionados = st.sidebar.multiselect(
    "Segment",
    segmentos,
    default=segmentos
)

# Aplicacao dos filtros
df_filtrado = df[
    df["year"].isin(anos_selecionados)
    & df["region"].isin(regioes_selecionadas)
    & df["category"].isin(categorias_selecionadas)
    & df["segment"].isin(segmentos_selecionados)
].copy()

st.sidebar.divider()

st.sidebar.caption(
    f"Records displayed: {len(df_filtrado):,}"
)

if st.sidebar.button(
    "Reset filters",
    use_container_width=True
):
    st.rerun()

# =====================================================
# CABECALHO
# =====================================================

st.title("Sample Superstore Analytics")

st.markdown(
    '<p class="subtitle">'
    'Interactive Business Intelligence Dashboard'
    '</p>',
    unsafe_allow_html=True
)

st.divider()

# =====================================================
# VALIDACAO DOS FILTROS
# =====================================================

if df_filtrado.empty:

    st.warning(
        "No data available for the selected filters. "
        "Please change your selections."
    )

    st.stop()

# =====================================================
# INDICADORES GERAIS
# =====================================================

total_vendas = df_filtrado["sales"].sum()
total_lucro = df_filtrado["profit"].sum()
total_pedidos = df_filtrado["order_id"].nunique()
total_clientes = df_filtrado["customer_id"].nunique()
total_produtos = df_filtrado["product_id"].nunique()
margem = margem_lucro(df_filtrado)

# =====================================================
# PAGINA 1 - OVERVIEW
# =====================================================

if pagina == "Overview":

    st.subheader("Business Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Sales",
        moeda(total_vendas)
    )

    col2.metric(
        "Total Profit",
        moeda(total_lucro)
    )

    col3.metric(
        "Profit Margin",
        f"{margem:.2f}%"
    )

    col4.metric(
        "Total Orders",
        f"{total_pedidos:,}"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Customers",
        f"{total_clientes:,}"
    )

    col2.metric(
        "Products",
        f"{total_produtos:,}"
    )

    col3.metric(
        "Average Discount",
        f"{df_filtrado['discount'].mean() * 100:.2f}%"
    )

    st.divider()

    st.subheader("Sales Performance")

    col1, col2 = st.columns(2)

    with col1:

        vendas_categoria = (
            df_filtrado
            .groupby("category", as_index=False)["sales"]
            .sum()
            .sort_values("sales", ascending=False)
        )

        fig = px.bar(
            vendas_categoria,
            x="category",
            y="sales",
            title="Sales by Category",
            text_auto=".2s",
            labels={
                "category": "Category",
                "sales": "Sales (USD)"
            }
        )

        grafico(fig)

    with col2:

        vendas_regiao = (
            df_filtrado
            .groupby("region", as_index=False)["sales"]
            .sum()
        )

        fig = px.pie(
            vendas_regiao,
            names="region",
            values="sales",
            title="Sales Distribution by Region",
            hole=0.5
        )

        grafico(fig)

    col1, col2 = st.columns(2)

    with col1:

        vendas_segmento = (
            df_filtrado
            .groupby("segment", as_index=False)["sales"]
            .sum()
            .sort_values("sales", ascending=False)
        )

        fig = px.bar(
            vendas_segmento,
            x="segment",
            y="sales",
            title="Sales by Customer Segment",
            text_auto=".2s",
            labels={
                "segment": "Segment",
                "sales": "Sales (USD)"
            }
        )

        grafico(fig)

    with col2:

        vendas_tempo = (
            df_filtrado
            .groupby("month_year", as_index=False)["sales"]
            .sum()
            .sort_values("month_year")
        )

        fig = px.line(
            vendas_tempo,
            x="month_year",
            y="sales",
            markers=True,
            title="Monthly Sales Evolution",
            labels={
                "month_year": "Month",
                "sales": "Sales (USD)"
            }
        )

        grafico(fig)


# =====================================================
# PAGINA 2 - COMMERCIAL ANALYSIS
# =====================================================

elif pagina == "Commercial Analysis":

    st.subheader("Commercial Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sales", moeda(total_vendas))
    col2.metric("Total Orders", f"{total_pedidos:,}")
    col3.metric("Customers", f"{total_clientes:,}")
    col4.metric(
        "Average Order Value",
        moeda(
            total_vendas / total_pedidos
            if total_pedidos > 0 else 0
        )
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        vendas_categoria = (
            df_filtrado
            .groupby("category", as_index=False)["sales"]
            .sum()
            .sort_values("sales", ascending=False)
        )

        fig = px.bar(
            vendas_categoria,
            x="category",
            y="sales",
            title="Sales by Category",
            color="category",
            text_auto=".2s"
        )

        grafico(fig)

    with col2:

        vendas_subcategoria = (
            df_filtrado
            .groupby("sub_category", as_index=False)["sales"]
            .sum()
            .sort_values("sales", ascending=True)
        )

        fig = px.bar(
            vendas_subcategoria,
            x="sales",
            y="sub_category",
            orientation="h",
            title="Sales by Sub-Category"
        )

        grafico(fig)

    col1, col2 = st.columns(2)

    with col1:

        vendas_regiao = (
            df_filtrado
            .groupby("region", as_index=False)["sales"]
            .sum()
            .sort_values("sales", ascending=False)
        )

        fig = px.bar(
            vendas_regiao,
            x="region",
            y="sales",
            title="Sales by Region",
            text_auto=".2s"
        )

        grafico(fig)

    with col2:

        vendas_segmento = (
            df_filtrado
            .groupby("segment", as_index=False)["sales"]
            .sum()
            .sort_values("sales", ascending=False)
        )

        fig = px.pie(
            vendas_segmento,
            names="segment",
            values="sales",
            title="Sales by Segment",
            hole=0.45
        )

        grafico(fig)

    st.divider()

    st.subheader("Sales Evolution")

    vendas_mensais = (
        df_filtrado
        .groupby("month_year", as_index=False)
        .agg(
            sales=("sales", "sum"),
            profit=("profit", "sum"),
            orders=("order_id", "nunique")
        )
        .sort_values("month_year")
    )

    fig = px.line(
        vendas_mensais,
        x="month_year",
        y=["sales", "profit"],
        markers=True,
        title="Monthly Sales and Profit",
        labels={
            "month_year": "Month",
            "value": "Amount (USD)",
            "variable": "Indicator"
        }
    )

    grafico(fig)

    st.subheader("Commercial Data")

    st.dataframe(
        vendas_mensais,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# PAGINA 3 - PROFITABILITY ANALYSIS
# =====================================================

elif pagina == "Profitability Analysis":

    st.subheader("Profitability Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Profit", moeda(total_lucro))
    col2.metric("Profit Margin", f"{margem:.2f}%")

    col3.metric(
        "Average Discount",
        f"{df_filtrado['discount'].mean() * 100:.2f}%"
    )

    col4.metric(
        "Average Profit per Order",
        moeda(
            total_lucro / total_pedidos
            if total_pedidos > 0 else 0
        )
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        lucro_categoria = (
            df_filtrado
            .groupby("category", as_index=False)
            .agg(
                profit=("profit", "sum"),
                sales=("sales", "sum")
            )
        )

        fig = px.bar(
            lucro_categoria,
            x="category",
            y="profit",
            title="Profit by Category",
            color="profit",
            text_auto=".2s"
        )

        grafico(fig)

    with col2:

        lucro_subcategoria = (
            df_filtrado
            .groupby("sub_category", as_index=False)
            .agg(
                profit=("profit", "sum"),
                sales=("sales", "sum")
            )
            .sort_values("profit", ascending=True)
        )

        fig = px.bar(
            lucro_subcategoria,
            x="profit",
            y="sub_category",
            orientation="h",
            title="Profit by Sub-Category",
            color="profit"
        )

        grafico(fig)

    st.divider()

    st.subheader("Discount Analysis")

    desconto_analise = (
        df_filtrado
        .groupby("discount", as_index=False)
        .agg(
            sales=("sales", "sum"),
            profit=("profit", "sum"),
            quantity=("quantity", "sum")
        )
    )

    desconto_analise["discount_percent"] = (
        desconto_analise["discount"] * 100
    )

    fig = px.scatter(
        desconto_analise,
        x="discount_percent",
        y="profit",
        size="sales",
        color="profit",
        hover_data=["sales", "quantity"],
        title="Discount vs. Profit",
        labels={
            "discount_percent": "Discount (%)",
            "profit": "Profit (USD)",
            "sales": "Sales (USD)"
        }
    )

    grafico(fig)

    st.divider()

    st.subheader("Product Profitability")

    produtos = (
        df_filtrado
        .groupby(
            ["product_id", "product_name"],
            as_index=False
        )
        .agg(
            sales=("sales", "sum"),
            profit=("profit", "sum"),
            quantity=("quantity", "sum")
        )
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Top 10 Most Profitable Products**")

        top_produtos = (
            produtos
            .sort_values("profit", ascending=False)
            .head(10)
        )

        fig = px.bar(
            top_produtos.sort_values("profit"),
            x="profit",
            y="product_name",
            orientation="h",
            title="Top 10 Products by Profit",
            labels={
                "profit": "Profit (USD)",
                "product_name": "Product"
            }
        )

        grafico(fig)

    with col2:

        st.markdown("**10 Products with Lowest Profit**")

        piores_produtos = (
            produtos
            .sort_values("profit", ascending=True)
            .head(10)
        )

        fig = px.bar(
            piores_produtos.sort_values("profit", ascending=False),
            x="profit",
            y="product_name",
            orientation="h",
            title="10 Lowest Profit Products",
            labels={
                "profit": "Profit (USD)",
                "product_name": "Product"
            }
        )

        grafico(fig)

    st.divider()

    st.subheader("Product Performance Table")

    tabela_produtos = produtos.sort_values(
        "profit",
        ascending=False
    )

    st.dataframe(
        tabela_produtos,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# RODAPE
# =====================================================

st.divider()

st.caption(
    "Sample Superstore Analytics | "
    "Data Analytics Portfolio Project | "
    "Python • Streamlit • Pandas • Plotly"
)
