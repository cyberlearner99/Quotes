import requests
from bs4 import BeautifulSoup as bs

def get_quotes():
    quotes = []
    i=1
    for i in range(1,11):
        url = f"https://quotes.toscrape.com/page/{i}/"
        response = requests.get(url)
        soup = bs(response.text, 'html.parser')
        quote_elements = soup.find_all('div', class_='quote')
        for quote in quote_elements:
            text = quote.find('span', class_='text').text
            author = quote.find('small', class_='author').text
            quotes.append({'text': text, 'author': author})
    return quotes


print(len(get_quotes()))