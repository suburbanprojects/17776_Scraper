from bs4 import BeautifulSoup, NavigableString, Tag
import requests, random, time

def scrape_17776(chap1):
    url = f"https://www.sbnation.com/c/secret-base/21410129/20020/chapter-1"
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

    try:
        request = requests.get(url, headers=headers)
        request.raise_for_status()

    except requests.RequestException as e:
        print(f"Error fetching page: {e}")
        return

    print(f"Successfully fetched page, status code: {request.status_code}")
    soup = BeautifulSoup(request.text, 'lxml')
    
    # Extract chapter title - try different selectors
    title = soup.find('h1') or soup.find('h2') or soup.find('title')
    if title:
        print(f"\n{'='*60}")
        print(title.get_text(strip=True))
        print(f"{'='*60}\n")
    
    print(f"Found {len(soup.find_all('p'))} paragraphs")

    found = False
    for para in soup.find_all('p'):
        text = para.get_text(strip=True)
        if text:
            print(text)
            time.sleep(1)
scrape_17776(1)
