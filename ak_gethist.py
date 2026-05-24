import akshare as ak
import pandas as pd
from pathlib import Path

cache_file = Path("data/daily/ak.sz000001.parquet")

if cache_file.exists():
    df = pd.read_parquet(cache_file)
else:
    df = ak.stock_zh_a_daily(symbol="sz000001", start_date="19910403", end_date="20241231", adjust="hfq")
    df.to_parquet(cache_file)

print(df.head())