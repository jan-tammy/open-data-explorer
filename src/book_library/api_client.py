from models import Book
import requests
import os

EMAIL = os.environ.get("EMAIL")

headers = {
    "User-Agent": f"BookExplorer ({EMAIL})"
}

url = "https://openlibrary.org/search.json"
params = {
    "q": "the hunger games suzanne collins",
    "fields": "title,author_name,key,first_publish_year,isbn",
    "limit": 5
}

response = requests.get(url, params = params, headers=headers)
response.raise_for_status()
print(response)
