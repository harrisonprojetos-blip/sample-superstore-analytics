-- Projeto: Sample Superstore
-- Fonte: documento Analise_Superstore_SQL.pdf
-- Secao 4: Analise de descontos

-- Consulta 1: Desempenho por faixa de desconto
SELECT
    CASE
        WHEN Discount = 0 THEN 'Sem desconto'
        WHEN Discount <= 0.20 THEN 'Ate 20%'
        WHEN Discount <= 0.40 THEN 'De 21% a 40%'
        ELSE 'Acima de 40%'
    END AS Faixa_Desconto,
    COUNT(*) AS Total_Registros,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total,
    ROUND(AVG(Profit), 2) AS Lucro_Medio
FROM Superstore
GROUP BY Faixa_Desconto
ORDER BY AVG(Discount);

-- Consulta 2: Impacto dos descontos nas subcategorias criticas
SELECT
    "Sub_category" AS Subcategoria,
    CASE
        WHEN Discount = 0 THEN 'Sem desconto'
        WHEN Discount <= 0.20 THEN 'Ate 20%'
        WHEN Discount <= 0.40 THEN 'De 21% a 40%'
        ELSE 'Acima de 40%'
    END AS Faixa_Desconto,
    COUNT(*) AS Total_Registros,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total,
    ROUND(100.0 * SUM(Profit) / SUM(Sales), 2) AS Margem_Lucro
FROM Superstore
WHERE "Sub_category" IN ('Tables','Bookcases','Supplies','Machines')
GROUP BY "Sub_category", Faixa_Desconto
ORDER BY Subcategoria, Faixa_Desconto;
