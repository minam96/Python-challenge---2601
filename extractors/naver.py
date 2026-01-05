from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

def extract_naver_jobs(keyword):
    jobs_db = []
    
    with sync_playwright() as p:
        # 서버 안정성을 위해 headless=True 권장 (테스트 시 False로 변경 가능)
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        # 검색 결과 페이지로 바로 이동
        page.goto(f"https://search.naver.com/search.naver?query={keyword}")
        
        try:
            # 1. 유저님이 찾으신 '_total' 태그가 나타날 때까지 최대 10초 대기
            page.wait_for_selector("span._total", timeout=10000)
            total_pages = int(page.locator("span._total").inner_text())
        except:
            # 태그를 못 찾으면 결과가 1페이지만 있다고 간주
            total_pages = 1

        print(f"총 {total_pages}페이지 수집을 시작합니다.")

        # 2. 알아낸 페이지 수만큼 반복
        for i in range(total_pages):
            print(f"수집 중... ({i+1}/{total_pages})")
            
            # 페이지 로딩 대기
            page.wait_for_load_state("networkidle")
            page.wait_for_timeout(2000) 

            content = page.content()
            soup = BeautifulSoup(content, "html.parser")
            jobs = soup.find_all("div", class_="realty_area")

            for job in jobs:
                anchor = job.find("a", class_="tit")
                title = anchor.get("title") if anchor else "NULL"
                link = job.find("a")["href"] if job.find("a") else "#"
                
                address_div = job.find("div", class_="address")
                name = address_div.text if address_div else "주소 없음"
                
                price_tag = job.find("strong", class_="price")
                price = price_tag.text if price_tag else "가격 정보 없음"

                jobs_db.append({
                    "title": title,
                    "name": name,
                    "price": price,
                    "link": link,
                })
            
            # 3. 다음 페이지가 있다면 '다음' 버튼 클릭
            if i < total_pages - 1:
                next_button = page.locator("a.spnew_bf.cmm_pg_next.on._next")
                if next_button.is_visible():
                    next_button.click()

        browser.close()
            
    return jobs_db