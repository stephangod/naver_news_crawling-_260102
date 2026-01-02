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
    image_tag = quote.select_one("img._LAZY_LOADING")
 
    
    if image_tag and image_tag.get("data-src"):
        image_url = image_tag.get("data-src") or image_tag.get("src")
        
        img_data = requests.get(image_url).content
        
        filename = f"images/{i}.jpg"  
        with open(filename,"wb")as f:
            f.write(img_data)
        print(f" -> 이미지 저장 완료:{img_data}")
