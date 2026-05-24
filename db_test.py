import duckdb

df = duckdb.sql("""
SELECT *
FROM 'data/daily/ak.sz000001.parquet'
WHERE date >= '2023-01-01' AND date <= '2023-03-31'
""").df()

print(df)
