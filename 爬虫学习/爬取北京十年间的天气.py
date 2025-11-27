import requests
import pandas as pd

url = 'https://tianqi.2345.com/Pc/GetHistory'

headers = {
    "Referer": "https://tianqi.2345.com/tq/54511.htm",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36"
}

def crawler_table(year,month):
    params = {
        "areaInfo[areaId]": 54511,
        "areaInfo[areaType]": 2,
        "date[year]": year,
        "date[month]": month
    }
    response = requests.get(url, params=params, headers=headers)

    # print(response.status_code)
    data = response.json()['data']

    df = pd.read_html(data)[0]

    # print(df.head())
    return df

df_list = []
for year in range(2011, 2022):
    for month in range(1, 13):
        df = crawler_table(year, month)
        df_list.append(df)

pd.concat(df_list).to_excel('北京十年间的天气数据.xlsx', index=False)
