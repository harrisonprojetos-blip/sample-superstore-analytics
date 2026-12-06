# Sample Superstore — Sales & Profitability Analytics

## Pipeline do Projeto

![Pipeline do Projeto](images/pipeline.png)

Projeto de Business Intelligence e Análise de Dados desenvolvido para investigar o desempenho comercial e a rentabilidade de uma operação varejista, transformando dados transacionais em informações para apoiar a tomada de decisão.

## Objetivo do projeto

Analisar os dados comerciais da Sample Superstore para identificar padrões de vendas, desempenho por região e categoria, comportamento dos segmentos de clientes e oportunidades de melhoria na rentabilidade.

## Perguntas de negócio

O projeto foi orientado pelas seguintes perguntas:

- Qual é o faturamento e o lucro total da operação?
- Como o desempenho comercial evolui ao longo do tempo?
- Quais categorias e subcategorias apresentam maior faturamento e rentabilidade?
- Quais regiões e segmentos possuem melhor desempenho?
- Qual é a relação entre descontos e lucro?
- Quais produtos apresentam prejuízo?
- Onde existem oportunidades de melhoria comercial?

## Fonte dos dados

Base pública Sample Superstore, obtida no Kaggle.

Características da base utilizada:

- 9.994 registros
- 21 colunas
- 5.009 clientes distintos
- 1.862 pedidos distintos
- 793 produtos distintos

## Pipeline de dados

O projeto foi desenvolvido seguindo as seguintes etapas:

1. **Obtenção dos dados:** aquisição da base pública Sample Superstore.
2. **Exploração com SQL:** consultas, filtros, agregações e análises exploratórias utilizando SQLite.
3. **Tratamento dos dados:** inspeção, limpeza, padronização e transformação utilizando Excel e Power Query.
4. **Análise e indicadores:** desenvolvimento de medidas e cálculos utilizando DAX.
5. **Visualização:** construção de um dashboard interativo no Power BI.
6. **Publicação:** desenvolvimento planejado de uma aplicação web utilizando Streamlit.

## Tratamento dos dados

Durante a preparação da base, foram realizadas verificações de qualidade e consistência:

- Verificação de registros duplicados.
- Identificação de valores ausentes e erros.
- Conversão e padronização de tipos de dados.
- Ajuste de colunas numéricas.
- Conversão de campos de data.
- Verificação de consistência dos valores de vendas, quantidade e descontos.
- Preservação de registros com lucro igual a zero.

A base tratada foi organizada com 9.994 registros e 21 colunas.

## Análises em SQL

Foram utilizadas consultas SQL para explorar os dados e responder às perguntas de negócio.

Principais recursos trabalhados:

- SELECT e WHERE
- GROUP BY e HAVING
- ORDER BY
- COUNT, SUM e AVG
- MIN e MAX
- CASE
- CTEs
- Funções de janela
- LAG
- Análises temporais e comparativas

## Indicadores e métricas

Os principais indicadores desenvolvidos no Power BI foram:

- Faturamento Total
- Lucro Total
- Margem de Lucro
- Quantidade de Pedidos
- Quantidade de Clientes

Também foram desenvolvidas classificações de ano e faixas de desconto para apoiar as análises.

## Dashboard Power BI

O relatório foi organizado em três páginas analíticas:

**1. Visão Geral**
- Indicadores de desempenho comercial.
- Evolução mensal do faturamento.
- Faturamento por categoria.

**2. Análise Comercial**
- Desempenho por região.
- Desempenho por segmento.
- Análises por categoria e subcategoria.
- Distribuição dos pedidos.

**3. Análise de Rentabilidade**
- Lucro por categoria e subcategoria.
- Margem por região.
- Impacto dos descontos.
- Ranking dos produtos com prejuízo.

O dashboard possui segmentações interativas por ano, região, categoria e segmento, sincronizadas entre as páginas.

## Principais conceitos aplicados

- Business Intelligence
- Análise exploratória de dados
- Data Cleaning e Data Quality
- SQL e agregações
- Power Query
- Indicadores de desempenho (KPIs)
- DAX
- Análise multidimensional
- Visualização de dados
- Data Storytelling
- Análise de rentabilidade

## Tecnologias utilizadas

- SQL (SQLite)
- Microsoft Excel
- Power Query
- Microsoft Power BI
- DAX
- Python e Streamlit — etapa de aplicação web em desenvolvimento
- GitHub

## Estrutura do projeto

A documentação, as consultas SQL, o relatório Power BI e a aplicação Streamlit serão organizados neste repositório.

## Próximas etapas

- Documentação técnica das análises e tratamentos.
- Organização dos arquivos e imagens do projeto.
- Desenvolvimento da aplicação interativa em Streamlit.
- Publicação da aplicação no Streamlit Community Cloud.

---

**Link do Streamlit** https://sample-superstore-analytics.streamlit.app/
