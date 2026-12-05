-- Projeto: Sample Superstore
-- Secao 5: Analise temporal
-- Considera order_date armazenada como texto no formato M/D/YYYY.

-- Consulta 1: Evolucao mensal
SELECT
    strftime(
        '%Y-%m',
        date(
            substr(order_date, -4, 4) || '-' ||
            printf('%02d', CAST(substr(order_date, 1,
                instr(order_date, '/') - 1) AS INTEGER)) || '-' ||
            printf('%02d', CAST(
                substr(
                    order_date,
                    instr(order_date, '/') + 1,
                    instr(substr(order_date, instr(order_date, '/') + 1), '/') - 1
                ) AS INTEGER
            ))
        )
    ) AS ano_mes,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total,
    COUNT(DISTINCT order_id) AS total_pedidos
FROM superstore
GROUP BY ano_mes
ORDER BY ano_mes;

-- Consulta 2: Desempenho anual
SELECT
    strftime('%Y', date(
        substr(order_date, -4, 4) || '-' ||
        printf('%02d', CAST(substr(order_date, 1,
            instr(order_date, '/') - 1) AS INTEGER)) || '-' ||
        printf('%02d', CAST(
            substr(
                order_date,
                instr(order_date, '/') + 1,
                instr(substr(order_date, instr(order_date, '/') + 1), '/') - 1
            ) AS INTEGER
        ))
    )) AS ano,
    SUM(sales) AS receita_total,
    SUM(profit) AS lucro_total,
    COUNT(DISTINCT order_id) AS total_pedidos,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS margem_lucro
FROM superstore
GROUP BY ano
ORDER BY ano;
