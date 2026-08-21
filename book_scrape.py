import requests
from bs4 import BeautifulSoup
import pandas as pd


headers = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:153.0) Gecko/20100101 Firefox/153.0"
}

url = "https://books.toscrape.com/"

response = requests.get(url, headers=headers)
# print(response.status_code)
soup = BeautifulSoup(response.content, "html.parser")
# print(soup)

cards = soup.select(".product_pod")
# print(cards)
all_scrapped_books = []
for card in cards:
    title = card.select_one("h3 a").text
    price = card.select_one(".price_color").text.replace("£","ksh ")
    # print(title,price)

    book_items = {
        "title": title,
        "price": price

    }
    all_scrapped_books.append(book_items)
# print(all_scrapped_books)
df = pd.DataFrame(all_scrapped_books)
print(df.to_excel("scrapped_books.xlsx"))




