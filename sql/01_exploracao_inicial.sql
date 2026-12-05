-- Projeto: Sample Superstore
-- Secao 1: Exploracao inicial dos dados

-- Consulta 1: Estrutura da tabela
PRAGMA table_info(superstore);

-- Consulta 2: Visualizacao dos registros
SELECT *
FROM superstore
LIMIT 10;

-- Consulta 3: Quantidade de registros
SELECT
    COUNT(*) AS total_linhas
FROM superstore;
