import requests
from bs4 import BeautifulSoup

def test_get_article():
    # 1. 复制你刚才在终端里刷出来的任意一个新闻链接
    article_url = "https://www.chinanews.com.cn/cj/2026/12-13/10747712.shtml" 
    
    headers = {"User-Agent": "Mozilla/5.0"}
    
    print(f"正在请求新闻详情页：{article_url} ...")
    response = requests.get(article_url, headers=headers)
    response.encoding = response.apparent_encoding
    
    soup = BeautifulSoup(response.text, "html.parser")
    
    # 2. 【核心任务】去网页 F12 找包着正文的 div 的 class，替换掉 "left_zw"
    content_div = soup.find("div", class_="left_zw") 
    
    if content_div:
        article_text = content_div.get_text(strip=True)
        print("\n====== 新闻正文 ======\n")
        print(article_text[:500] + "\n\n(后面省略...)")
    else:
        print("没找到正文！请检查 class 名字是否填错。")

if __name__ == "__main__":
    test_get_article()