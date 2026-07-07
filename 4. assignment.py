import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# 과제 요구사항: 원하는 태그 하나 선택 (truth로 설정)
selected_tag = "truth"

# 시작 URL을 해당 태그 페이지로 설정
base_url = "https://quotes.toscrape.com"
url = f"{base_url}/tag/{selected_tag}/"
data_list = []

print(f"[{selected_tag}] 태그에 대한 크롤링을 시작합니다...")

while url:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    quotes = soup.select('.quote')
    
    for q in quotes:
        text = q.select_one('.text').text
        author = q.select_one('.author').text
        
        # 저자 상세 페이지 링크 추출
        about_link = q.select_one('a[href^="/author/"]')['href']
        author_url = base_url + about_link
        
        # 저자 상세 페이지 크롤링
        auth_resp = requests.get(author_url)
        auth_soup = BeautifulSoup(auth_resp.text, 'html.parser')
        
        born_date = auth_soup.select_one('.author-born-date').text
        born_loc = auth_soup.select_one('.author-born-location').text
        
        data_list.append({
            "명언": text,
            "저자": author,
            "생년월일": born_date,
            "출생지": born_loc
        })
        time.sleep(0.1)
        
    # 해당 태그 페이지 안에서의 'Next' 버튼 확인
    next_btn = soup.select_one('.pager .next a')
    if next_btn:
        url = base_url + next_btn['href']
    else:
        url = None

# CSV 파일로 저장
df = pd.DataFrame(data_list)
df.to_csv("quotes_data.csv", index=False, encoding="utf-8-sig")
print(f"★ [{selected_tag}] 크롤링 완료! quotes_data.csv 파일이 업데이트되었습니다.")
