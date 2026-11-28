import requests
prices = []

for page in range(1, 51):
    url = f"http://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url)
    response.encoding = "utf-8"
    parts = response.text.split("£")
    for item in parts[1:]:
        price = item.split("<")[0].strip()
        prices.append("£" + price)

for price in prices:
    print(price)