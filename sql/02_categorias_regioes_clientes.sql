-- Projeto: Sample Superstore
-- Secoes 2 e 3: Categorias, subcategorias, regioes e clientes

-- Consulta 1: Desempenho por categoria
SELECT
    category AS categoria,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total
FROM superstore
GROUP BY category
ORDER BY lucro_total DESC;

-- Consulta 2: Desempenho por subcategoria
SELECT
    sub_category AS subcategoria,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total,
    SUM(quantity) AS unidades_vendidas
FROM superstore
GROUP BY sub_category
ORDER BY lucro_total DESC;

-- Consulta 3: Desempenho por regiao
SELECT
    region AS regiao,
    COUNT(DISTINCT order_id) AS total_pedidos,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS margem_lucro
FROM superstore
GROUP BY region
ORDER BY receita_total DESC;

-- Consulta 4: Desempenho por segmento de clientes
SELECT
    segment AS segmento,
    COUNT(DISTINCT customer_id) AS total_clientes,
    COUNT(DISTINCT order_id) AS total_pedidos,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total
FROM superstore
GROUP BY segment
ORDER BY receita_total DESC;
