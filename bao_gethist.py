import baostock as bs
import pandas as pd
from pathlib import Path

cache_file = Path("data/daily/bao.sz.000001.parquet")

if cache_file.exists():
    df = pd.read_parquet(cache_file)
else:
    #### 登陆系统 ####
    lg = bs.login()
    if lg.error_code != '0':
        print(f'login respond code: {lg.error_code}, msg:{lg.error_msg}')

    #### 获取历史K线数据 ####
    # 详细指标参数，参见“历史行情指标参数”章节
    rs = bs.query_history_k_data_plus("sz.000001",
        "date,code,open,high,low,close,preclose,volume,amount,adjustflag,turn,tradestatus,pctChg,peTTM,pbMRQ,psTTM,pcfNcfTTM,isST",
        start_date='1991-04-03', end_date='2024-12-31', 
        frequency="d", adjustflag="1") #frequency="d"取日k线，adjustflag="3"默认不复权
    if rs.error_code != '0':
        print(f'query_history_k_data_plus respond error_code: {rs.error_code}, error_msg:{rs.error_msg}')

    result = rs.get_data()
    df = pd.DataFrame(result)
    df.to_parquet(cache_file)

    #### 登出系统 ####
    bs.logout()

print(df.head())
print(df.tail())
