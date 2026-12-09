import requests
from bs4 import BeautifulSoup
import csv  # 引入专门处理表格的工具

url = "http://quotes.toscrape.com/" 
headers = {"User-Agent": "Mozilla/5.0"}

print("正在请求网页...")
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
quotes = soup.find_all("div", class_="quote")

print(f"共找到 {len(quotes)} 条名言，准备存入表格...")

# 1. 打开（或创建）一个叫 quotes.csv 的文件
# encoding='utf-8-sig' 是为了让 Excel 打开时不会出现乱码
with open("quotes.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    
    # 2. 先写表头（第一行）
    writer.writerow(["名言内容", "作者"])
    
    # 3. 循环提取并写入每一行
    for q in quotes:
        text = q.find("span", class_="text").get_text()
        author = q.find("small", class_="author").get_text()
        writer.writerow([text, author])
        print(f"已保存: {author}")

print("\n✅ 数据全部抓取并保存成功！请去文件夹里找 quotes.csv")