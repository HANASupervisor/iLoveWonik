from pytrends.request import TrendReq
import pandas as pd
import matplotlib.pyplot as plt
import koreanize_matplotlib
# timeout=(10, 25), 10: 접속 타임아웃, 25: read 타임아웃
# backoff_factor=20: 다시 시도할 때 마다 20초, 40초씩 대기 시간을 늘림
pytrend = TrendReq(hl='ko', tz=540, timeout=(10, 25), retries=3,backoff_factor=20)

#pytrend = TrendReq()
kw_list = ['AI']
pytrend.build_payload(kw_list, geo='US', timeframe='now 7-d', gprop='')
result_dict = pytrend.related_queries()
top_df = result_dict[kw_list[0]]['top']
print(top_df.head())






