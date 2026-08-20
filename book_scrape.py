import requests

headers = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:153.0) Gecko/20100101 Firefox/153.0"
}

url = "https://books.toscrape.com/"

response = requests.get(url, headers=headers)
print(response.status_code)