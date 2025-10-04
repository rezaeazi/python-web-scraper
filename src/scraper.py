import requests
from bs4 import BeautifulSoup

def simple_scraper(url):
    """
    give a URL
    """
    try:
        #1
        response = requests.get(URL)
        response.raise_for_status()
        #2
        soup = BeautifulSoup(response.text, 'html.parser')
        #3
        title = soup.find('title').text if soup.find('title') else 'not found'
        print(f'page title: {title}\n')

        print('extracted paragraghs:')
        paragraphs = soup.find_all('p')
        for i, p in enumerate(paragraphs[:5]):
            print(f' {i+1}. {p.text[:80]}...')

    except requests.exceptions.RequestException as e:
        print(f'connection / request error: {e}')
    except Exception as e:
        print(f'general error: {e}')

target_url = 'http://books.toscrape.com'
print(f' scraping: {target_url}\n')
simple_scraper(target_url)