import os
import re
import requests
# import pandas as pd
import bs4

url = "https://image.baidu.com/search/index?tn=baiduimage&ps=1&ct=201326592&lm=-1&cl=2&nc=1&ie=utf-8&dyTabStr=MCwxMiwzLDEsMiwxMyw3LDYsNSw5&word=%E5%B0%8F%E5%A7%90%E5%A7%90%E5%9B%BE%E7%89%87"

headers = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Referer": "https://www.baidu.com/",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6,sl;q=0.5",
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.190 Safari/537.36'
}

response = requests.get(url, headers=headers, timeout=10)
# print(response.text)
response.encoding = "utf-8"
print(response.status_code)
# print(response.encoding)

html = response.text

bs = bs4.BeautifulSoup(html, "html.parser")
img_url_list = re.findall(r'"objURL":"(.*?)"', html)
# imgs = bs.find_all("img")
# print(imgs)
# for img in imgs:
#     src = img["src"]
#     # name = img["alt"]
#     # print(name, src)
#     # src = "https://www.sucai999.com" + src
#     filename = os.path.basename(src)
#     with open(f"图片/{filename}", 'wb')as f:
#         resp_img = requests.get(src)
#         f.write(resp_img.content)
img_path = "D:\电影"
if not os.path.exists(img_path):
    os.makedirs(img_path)
# print(img_path)
count = 0
for img_url in img_url_list:
    try:
        res = requests.get(img_url, headers=headers)
        if res.status_code == 200:
            count += 1
            filename = os.path.join(img_path, f"图片{str(count)}.jpg")
            print(filename)
            with open(filename, "wb") as f:
                f.write(res.content)
            print(f"成功下载第{count}张图片", img_url)
    except Exception as e:
        pass