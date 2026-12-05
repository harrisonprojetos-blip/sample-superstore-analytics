-- Projeto: Sample Superstore
-- Fonte: documento Analise_Superstore_SQL.pdf
-- Secoes 6 e 7: Rentabilidade e indicadores gerais

-- Consulta 1: Produtos com maior prejuizo
SELECT
    "Product_name" AS Produto,
    Category AS Categoria,
    "Sub_category" AS Subcategoria,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total,
    SUM(Quantity) AS Unidades_Vendidas,
    ROUND(100.0 * SUM(Profit) / SUM(Sales), 2) AS Margem_Lucro
FROM Superstore
GROUP BY "Product_name", Category, "Sub_category"
HAVING SUM(Profit) < 0
ORDER BY Lucro_Total ASC
LIMIT 20;

-- Consulta 2: Rentabilidade por categoria
SELECT
    Category AS Categoria,
    COUNT(DISTINCT "Product Name") AS Total_Produtos,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total,
    SUM(CASE WHEN Profit < 0 THEN Profit ELSE 0 END) AS Prejuizo_Acumulado,
    COUNT(CASE WHEN Profit < 0 THEN 1 END) AS Registros_Com_Prejuizo,
    ROUND(100.0 * SUM(Profit) / SUM(Sales), 2) AS Margem_Lucro
FROM Superstore
GROUP BY Category
ORDER BY Lucro_Total ASC;

-- Consulta 3: Rentabilidade por subcategoria
SELECT
    "Sub-Category" AS Subcategoria,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total,
    SUM(Quantity) AS Unidades_Vendidas,
    ROUND(100.0 * SUM(Profit) / SUM(Sales), 2) AS Margem_Lucro
FROM Superstore
GROUP BY "Sub-Category"
ORDER BY Lucro_Total ASC;

-- Consulta 4: KPIs gerais do negocio
SELECT
    COUNT(*) AS Total_Registros,
    COUNT(DISTINCT "Order ID") AS Total_Pedidos,
    COUNT(DISTINCT "Customer ID") AS Total_Clientes,
    COUNT(DISTINCT "Product ID") AS Total_Produtos,
    ROUND(SUM(Sales), 2) AS Receita_Total,
    ROUND(SUM(Profit), 2) AS Lucro_Total,
    ROUND(100.0 * SUM(Profit) / SUM(Sales), 2) AS Margem_Lucro,
    ROUND(AVG(Discount) * 100, 2) AS Desconto_Medio
FROM Superstore;
