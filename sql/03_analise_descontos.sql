-- Projeto: Sample Superstore
-- Secao 4: Analise de descontos

-- Consulta 1: Desempenho por faixa de desconto
SELECT
    CASE
        WHEN discount = 0 THEN 'Sem desconto'
        WHEN discount <= 0.20 THEN 'Ate 20%'
        WHEN discount <= 0.40 THEN 'De 21% a 40%'
        ELSE 'Acima de 40%'
    END AS faixa_desconto,
    COUNT(*) AS total_registros,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total,
    ROUND(AVG(profit), 2) AS lucro_medio
FROM superstore
GROUP BY faixa_desconto
ORDER BY AVG(discount);

-- Consulta 2: Impacto dos descontos nas subcategorias criticas
SELECT
    sub_category AS subcategoria,
    CASE
        WHEN discount = 0 THEN 'Sem desconto'
        WHEN discount <= 0.20 THEN 'Ate 20%'
        WHEN discount <= 0.40 THEN 'De 21% a 40%'
        ELSE 'Acima de 40%'
    END AS faixa_desconto,
    COUNT(*) AS total_registros,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS margem_lucro
FROM superstore
WHERE sub_category IN ('Tables', 'Bookcases', 'Supplies', 'Machines')
GROUP BY sub_category, faixa_desconto
ORDER BY subcategoria, faixa_desconto;
