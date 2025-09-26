import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import json



def parse_data_authors():
    url = "http://quotes.toscrape.com/"
    author_links_ = set()
    while True:
        html_doc = requests.get(url)
        if html_doc.status_code == 200:
            soup = BeautifulSoup(html_doc.text, 'lxml')
            links_obj =soup.select(".quote a[href*='/author/']")
            for a in links_obj:
                link = urljoin(url, a['href'])
                author_links_.add(link)
            next_a = soup.select_one("li.next > a")
            if not next_a:
                break
            url = urljoin(url, next_a['href'])

    authors = []
    for link in author_links_:
        page = requests.get(link)
        if page.status_code == 200:
            soup = BeautifulSoup(page.text, 'lxml')
            fullname = soup.find('h3', attrs = {"class":"author-title"}).text
            born_date = soup.find('span', attrs = {"class": "author-born-date"}).text
            born_location = soup.find('span', attrs = {'class': 'author-born-location'}).text
            description = soup.find('div', attrs = {'class': 'author-description'}).text.strip()

            authors.append({
                'fullname': fullname,
                'born_date': born_date,
                'born_location': born_location,
                'description': description
            })
    return authors

def parse_data_quotes():
    url = "http://quotes.toscrape.com/"
    quotes = []
    while True:
        html_doc = requests.get(url)
        if html_doc.status_code == 200:
            soup = BeautifulSoup(html_doc.text, 'lxml')
            quotes_objs = soup.select(".quote")

            for q in quotes_objs:
                tags = [t.get_text(strip=True) for t in q.select(".tags a.tag")]
                author = q.find('small', attrs={'class': 'author'}).text
                quote = q.find('span', attrs = {'class': 'text'}).text
                quotes.append({
                    'tags': tags,
                    'author': author,
                    'quote': quote
                })
            next_a = soup.select_one("li.next > a")
            if not next_a:
                break
            url = urljoin(url, next_a["href"])
    return quotes



if __name__ == "__main__":
    store = parse_data_authors()
    with open ("authors.json", 'w', encoding = 'utf-8') as f:
        json.dump(store,f, ensure_ascii = False, indent = 4)
    print(f"Saved {len(store)} authors in authors.json")

    quotes_data = parse_data_quotes()
    with open ('quotes.json', 'w', encoding= 'utf-8') as f:
        json.dump(quotes_data,f,ensure_ascii= False, indent = 4)
    print(f"Saved {len(quotes_data)} quotes in quotes.json")


