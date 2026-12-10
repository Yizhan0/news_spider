import requests
from bs4 import BeautifulSoup
import csv

def fetch_quotes(url):
    # 【第2周要求】加入异常处理，防止网页打不开直接崩溃
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        print(f"正在请求网页: {url} ...")
        response = requests.get(url, headers=headers, timeout=5)
        response.raise_for_status() # 如果状态码不是200，直接抛出异常
        return response.text
    except Exception as e:
        print(f"请求失败，错误信息: {e}")
        return None

def parse_quotes(html_text):
    # 【第2周要求】封装成函数，只负责解析
    soup = BeautifulSoup(html_text, "html.parser")
    quotes = soup.find_all("div", class_="quote")
    data = []
    for q in quotes:
        text = q.find("span", class_="text").get_text()
        author = q.find("small", class_="author").get_text()
        data.append([text, author])
    return data

def save_to_csv(data, filename):
    # 把数据存入CSV
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["名言内容", "作者"])
        writer.writerows(data)
    print(f"成功保存 {len(data)} 条数据到 {filename}")

# 主程序
if __name__ == "__main__":
    url = "http://quotes.toscrape.com/"
    html = fetch_quotes(url)
    if html:
        quotes_data = parse_quotes(html)
        save_to_csv(quotes_data, "quotes_v2.csv")
       
