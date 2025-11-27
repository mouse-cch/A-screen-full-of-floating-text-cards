import requests
from bs4 import BeautifulSoup
x = requests.get("http://www.xinhuanet.com")
x.encoding = 'utf-8'
soup = BeautifulSoup(x.content, 'html.parser')
