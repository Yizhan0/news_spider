import requests
from bs4 import BeautifulSoup
import time

def main():
    list_url = "https://www.chinanews.com.cn/scroll-news/news1.html"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    # 第一步：请求列表页
    print(">>> 1. 正在请求新闻列表页...")
    try:
        res_list = requests.get(list_url, headers=headers, timeout=10)
        res_list.raise_for_status()
        res_list.encoding = res_list.apparent_encoding
        soup_list = BeautifulSoup(res_list.text, "html.parser")
    except Exception as e:
        print(f"列表页请求失败：{e}")
        return

    # 第二步：提取前 3 条新闻的链接
    print(">>> 2. 正在提取前 3 条新闻链接...")
    news_items = soup_list.find_all("div", class_="dd_bt")
    
    if not news_items:
        print("没有找到 class='dd_bt' 的元素，网页结构可能变了！")
        return

    # 只取前 3 条做测试
    for i, item in enumerate(news_items[:3]):
        a_tag = item.find("a")
        if not a_tag:
            continue
            
        title = a_tag.get_text(strip=True)
        href = a_tag.get("href")
        
        if href.startswith("/"):
            href = "https://www.chinanews.com.cn" + href
            
        print(f"\n--- 正在爬取第 {i+1} 条新闻 ---")
        print(f"标题: {title}")
        print(f"链接: {href}")

        # 第三步：进入详情页抓正文
        try:
            res_detail = requests.get(href, headers=headers, timeout=10)
            res_detail.encoding = res_detail.apparent_encoding
            soup_detail = BeautifulSoup(res_detail.text, "html.parser")
            
            # 找正文 div
            content_div = soup_detail.find("div", class_="left_zw")
            if content_div:
                text = content_div.get_text(strip=True)
                print(f"✅ 正文提取成功，前 40 个字是：\n{text[:40]}...")
            else:
                print("❌ 没找到正文 (class='left_zw' 可能不对，或者网页没加载出来)")
                
        except Exception as e:
            print(f"❌ 详情页请求失败: {e}")

        # 安全工程师素养：每次请求停 1 秒，防止把对方服务器打挂
        time.sleep(1)

    print("\n>>> 全部任务执行完毕！")

if __name__ == "__main__":
    main()