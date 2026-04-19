import os
import sys

# connect scraper to Django project
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'backend')))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

import django
django.setup()

from books.models import Book
import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"

def scrape_books():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, 'html.parser')

    books = []  # ✅ FIX: define list

    for book in soup.select('.product_pod'):
        title = book.h3.a['title']
        price = book.select_one('.price_color').text

        # save into DB
book_obj, created = Book.objects.get_or_create(
    title=title,
    defaults={
        "author": "Unknown",
        "description": "Scraped book",
        "rating": 0,
        "reviews": "No reviews",
        "book_url": "https://books.toscrape.com/"
    }
)

if created:
    print(f"Added: {title}")

if __name__ == "__main__":
    data = scrape_books()
    for book in data:
        print(book)