import requests
from bs4 import BeautifulSoup
import csv

URL = "https://books.toscrape.com/"

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

# Find product list
books = soup.find_all("article", class_="product_pod")

# Create CSV file
with open("products.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Product Name", "Price", "Rating"])

    for book in books:
        # Product Name
        name = book.h3.a["title"]

        # Price
        price = book.find("p", class_="price_color").text

        # Rating
        rating = book.find("p")["class"][1]  # Example: "Three", "Five"

        writer.writerow([name, price, rating])

print("✅ Scraping Complete! Data saved in products.csv")
