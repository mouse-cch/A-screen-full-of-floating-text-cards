import requests
from bs4 import BeautifulSoup

print('--------------------------------------------')
x = requests.get("https://www.baidu.com")
x.encoding = 'utf-8'
soup = BeautifulSoup(x.text, 'html.parser')

first_link = soup.find("a")
print(first_link)
print("-----------------------------------")

first_link_url = first_link.get('href')
print(first_link_url)
print('-----------------------------------')

x = requests.get(first_link_url)
x.encoding = 'utf-8'
soup2 = BeautifulSoup(x.text, 'html.parser')
print('-----------------------------------------')

first_link2 = soup2.find("a")
print(first_link2)
print('---------------------------------------')

first_link2_url = first_link2.get('href')
first_link2_text = first_link2.get_text()
print(first_link2_url)
print(first_link2_text)

with open("HTML样例.html", encoding='utf-8') as f:
    contents = f.read()
    soup = BeautifulSoup(contents, 'html.parser')
    div_node = soup.find("div", id="app")

    print(div_node)
    print("-" * 30)
    print(type(soup))
    print(type(div_node))
    print(div_node.attrs)
    print("-" * 30)

    links = div_node.find_all("a")
    for link in links:
        print(link.name, link["href"], link.get_text())
