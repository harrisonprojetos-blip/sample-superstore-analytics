-- Projeto: Sample Superstore
-- Fonte: documento Analise_Superstore_SQL.pdf
-- Secoes 2 e 3: Categorias, subcategorias, regioes e clientes

-- Consulta 1: Desempenho por categoria
SELECT
    category AS Categoria,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total
FROM Superstore
GROUP BY category
ORDER BY Lucro_Total DESC;

-- Consulta 2: Desempenho por subcategoria
SELECT
    "Sub_category" AS Subcategoria,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total,
    SUM(Quantity) AS Unidades_Vendidas
FROM Superstore
GROUP BY "Sub_category"
ORDER BY Lucro_Total DESC;

-- Consulta 3: Desempenho por regiao
SELECT
    Region AS Regiao,
    COUNT(DISTINCT "Order_id") AS Total_Pedidos,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total,
    ROUND(100.0 * SUM(Profit) / SUM(Sales), 2) AS Margem_Lucro
FROM Superstore
GROUP BY Region
ORDER BY Receita_Total DESC;

-- Consulta 4: Desempenho por segmento de clientes
SELECT
    Segment AS Segmento,
    COUNT(DISTINCT "Customer_id") AS Total_Clientes,
    COUNT(DISTINCT "Order_id") AS Total_Pedidos,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total
FROM Superstore
GROUP BY Segment
ORDER BY Receita_Total DESC;
