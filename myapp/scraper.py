import requests
from bs4 import BeautifulSoup

def scrape_news():
    url = "https://www.manoramanews.com/latest-news.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    news_list = []

    for item in soup.find_all('h2'):
        text = item.get_text(strip=True)
        if text:
            news_list.append(text)

    return news_list