-- Projeto: Sample Superstore
-- Secoes 6 e 7: Rentabilidade e indicadores gerais

-- Consulta 1: Produtos com maior prejuizo
SELECT
    product_name AS produto,
    category AS categoria,
    sub_category AS subcategoria,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total,
    SUM(quantity) AS unidades_vendidas,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS margem_lucro
FROM superstore
GROUP BY product_name, category, sub_category
HAVING SUM(profit) < 0
ORDER BY lucro_total ASC
LIMIT 20;

-- Consulta 2: Rentabilidade por categoria
SELECT
    category AS categoria,
    COUNT(DISTINCT product_name) AS total_produtos,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total,
    SUM(CASE WHEN profit < 0 THEN profit ELSE 0 END) AS prejuizo_acumulado,
    COUNT(CASE WHEN profit < 0 THEN 1 END) AS registros_com_prejuizo,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS margem_lucro
FROM superstore
GROUP BY category
ORDER BY lucro_total ASC;

-- Consulta 3: Rentabilidade por subcategoria
SELECT
    sub_category AS subcategoria,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total,
    SUM(quantity) AS unidades_vendidas,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS margem_lucro
FROM superstore
GROUP BY sub_category
ORDER BY lucro_total ASC;

-- Consulta 4: KPIs gerais do negocio
SELECT
    COUNT(*) AS total_registros,
    COUNT(DISTINCT order_id) AS total_pedidos,
    COUNT(DISTINCT customer_id) AS total_clientes,
    COUNT(DISTINCT product_id) AS total_produtos,
    ROUND(SUM(sales), 2) AS receita_total,
    ROUND(SUM(profit), 2) AS lucro_total,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS margem_lucro,
    ROUND(AVG(discount) * 100, 2) AS desconto_medio
FROM superstore;
