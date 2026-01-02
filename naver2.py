import requests
from bs4 import BeautifulSoup
import os

url = "https://news.naver.com/section/105"

response = requests.get(url)
response.raise_for_status()


soup = BeautifulSoup(response.text, "html.parser")
quotes = soup.select("li.sa_item")


os.makedirs("images",exist_ok=True)

for i, quote in enumerate(quotes, 1):
    title = quote.select_one(".sa_text_title").get_text(strip=True)
    company = quote.select_one(".sa_text_press").get_text(strip=True)
    print(i)
    print(title)
    print(company)


    article_link = quote.select_one("a")["href"]

    article_res = requests.get(article_link)
    article_res.raise_for_status()
    article_soup = BeautifulSoup(article_res.text, "html.parser")

    # 기사별 폴더 생성
    folder_path = os.path.join("images", f"{i}_{safe_title}")
    os.makedirs(folder_path, exist_ok=True)
    # big_image_tags = article_soup.select_one("div.nbd_a._LAZY_LOADING_ERROR_HIDE img")  # 예시, 실제는 확인 필요

    # # <article> 안 모든 _LAZY_LOADING 이미지 선택

    big_image_tags = article_soup.select("img._LAZY_LOADING")
    for idx, img_tag in enumerate(big_image_tags, start=1):
        if big_image_tags:
            big_image_url = img_tag.get("src") or img_tag.get("data-src")
            
            if big_image_url:
                img_data = requests.get(big_image_url).content
                filename = f"images/{i}_{idx}.jpg"  
                filename = os.path.join(folder_path, f"{idx}.jpg") 
                with open(filename,"wb")as f:
                    f.write(img_data)
                print(f"{i}번째 기사 이미지 저장 완료")
            else:
                print(f"{i}번째 기사 이미지 URL 없음")