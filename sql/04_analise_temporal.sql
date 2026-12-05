-- Projeto: Sample Superstore
-- Fonte: documento Analise_Superstore_SQL.pdf
-- Secao 5: Analise temporal
-- A consulta considera Order_date armazenada como texto no formato M/D/YYYY.

-- Consulta 1: Evolucao mensal
SELECT
    strftime(
        '%Y-%m',
        date(
            substr("Order_date", -4, 4) || '-' ||
            printf('%02d', CAST(substr("Order_date", 1,
                instr("Order_date", '/') - 1) AS INTEGER)) || '-' ||
            printf('%02d', CAST(
                substr(
                    "Order_date",
                    instr("Order_date", '/') + 1,
                    instr(substr("Order_date", instr("Order_date", '/') + 1), '/') - 1
                ) AS INTEGER
            ))
        )
    ) AS Ano_Mes,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total,
    COUNT(DISTINCT "Order_id") AS Total_Pedidos
FROM Superstore
GROUP BY Ano_Mes
ORDER BY Ano_Mes;

-- Consulta 2: Desempenho anual
SELECT
    strftime('%Y', date(
        substr("Order_date", -4, 4) || '-' ||
        printf('%02d', CAST(substr("Order_date", 1,
            instr("Order_date", '/') - 1) AS INTEGER)) || '-' ||
        printf('%02d', CAST(
            substr(
                "Order_date",
                instr("Order_date", '/') + 1,
                instr(substr("Order_date", instr("Order_date", '/') + 1), '/') - 1
            ) AS INTEGER
        ))
    )) AS Ano,
    SUM(Sales) AS Receita_Total,
    SUM(Profit) AS Lucro_Total,
    COUNT(DISTINCT "Order_id") AS Total_Pedidos,
    ROUND(100.0 * SUM(Profit) / SUM(Sales), 2) AS Margem_Lucro
FROM Superstore
GROUP BY Ano
ORDER BY Ano;
