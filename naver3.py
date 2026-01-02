import os
import requests
from bs4 import BeautifulSoup
import time

# 뉴스 섹션 URL
base_url = "https://news.naver.com/section/105"

# 이미지 저장 폴더
os.makedirs("images", exist_ok=True)

# 1. 섹션 페이지 가져오기
response = requests.get(base_url)
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")

# 2. 기사 링크 추출 (li.sa_item 안 a 태그)
quotes = soup.select("li.sa_item a")
print(f"총 {len(quotes)}개의 기사 발견")

# 3. 각 기사 순회
for i, quote in enumerate(quotes, start=1):
    article_link = quote["href"]

    # 기사 페이지 요청
    article_res = requests.get(article_link)
    article_res.raise_for_status()
    article_soup = BeautifulSoup(article_res.text, "html.parser")

    # 기사 제목 추출
    title_tag = article_soup.select_one("h2")  # 실제 제목 선택자는 페이지마다 다름
    article_title = title_tag.get_text(strip=True) if title_tag else f"article_{i}"

    # 언론사
    press_tag = article_soup.select_one("span.press_logo")  # 실제 언론사 선택자 확인 필요
    press_name = press_tag.get_text(strip=True) if press_tag else "unknown"

    print(i)
    print(article_title)
    print(press_name)

    # 안전한 폴더명 만들기
    safe_title = "".join(c for c in article_title if c.isalnum() or c in "_- ")
    folder_path = os.path.join("images", f"{i}_{safe_title}")
    os.makedirs(folder_path, exist_ok=True)

    # 기사 내 모든 이미지 선택 (_LAZY_LOADING 클래스 기준)
    big_image_tags = article_soup.select("img._LAZY_LOADING")
    if not big_image_tags:
        print(f"{i}번째 기사 이미지 없음")
        continue

    # 이미지 다운로드
    for idx, img_tag in enumerate(big_image_tags, start=1):
        big_image_url = img_tag.get("src") or img_tag.get("data-src")
        if big_image_url:
            img_data = requests.get(big_image_url).content
            filename = os.path.join(folder_path, f"{idx}.jpg")
            with open(filename, "wb") as f:
                f.write(img_data)
            print(f"{i}번째 기사 {idx}번째 이미지 저장 완료")
        else:
            print(f"{i}번째 기사 {idx}번째 이미지 URL 없음")

    # 서버 부담 줄이기
    time.sleep(0.5)
    
    '''
    🔑 포인트

    기사별 폴더 생성

    images/기사번호_기사제목/ 형태로 폴더 생성

    이미지 순서대로 저장

    이미지 파일명: 1.jpg, 2.jpg, ...

    덮어쓰기 방지

    Lazy-loading 이미지 처리

    _LAZY_LOADING 클래스 사용

    src 없으면 data-src 확인

    기사 순회

    enumerate(quotes, start=1)로 번호 자동 카운트

    서버 부담 줄이기

    time.sleep(0.5)로 요청 사이 딜레이 추가
    '''