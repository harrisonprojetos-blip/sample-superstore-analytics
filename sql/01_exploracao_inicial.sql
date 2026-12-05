-- Projeto: Sample Superstore
-- Fonte: documento Analise_Superstore_SQL.pdf
-- Secao 1: Exploracao inicial dos dados

-- Consulta 1: Estrutura da tabela
PRAGMA table_info(Superstore);

-- Consulta 2: Visualizacao dos registros
SELECT *
FROM Superstore
LIMIT 10;

-- Consulta 3: Quantidade de registros
SELECT
    COUNT(*) AS Total_Linhas
FROM Superstore;
