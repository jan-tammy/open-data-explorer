import requests
import os
from dotenv import load_dotenv
from models import Book

load_dotenv()

email = os.getenv("EMAIL")

# Base API Client: General purpose HTTP functionality, parent class
class BaseAPIClient:
    """General purpose HTTP client for interacting with APIs."""

    def __init__(self, base_url: str, timeout: int = 30, headers: dict[str, str] | None = None):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout

        # Reusable session
        self.session = requests.Session()
        if headers:
            self.session.headers.update(headers)

    def _request(
            self,
            method: str,
            endpoint: str,
            params: dict | None = None,
            json: dict | None = None
    ) -> dict | None:
        """Handle common HTTP functionality."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        response = self.session.request(
            method = method,
            url = url,
            params = params,
            json = json,
            timeout = self.timeout
        )

        response.raise_for_status()

        # DELETE etc may return empty response
        if not response.content:
            return None

        return response.json()


    def get(self, endpoint: str, params : dict | None = None) -> dict:
        data = self._request("GET",endpoint=endpoint, params=params)
        
        # Ensure that response is a dictionary
        if not isinstance(data, dict):
            raise ValueError("Expected a JSON object in API response.")

        return data

    def post(self, endpoint: str, json: dict | None = None):
        return self._request("POST",endpoint,json=json)

    def put(self, endpoint: str, json: dict | None = None):
        return self._request("PUT",endpoint,json=json)

    def patch(self, endpoint: str, json: dict | None = None):
        return self._request("PATCH",endpoint,json=json)

    def delete(self, endpoint: str):
        return self._request("DELETE", endpoint)




# OpenLibraryClient: Open Library-specific functionality: search, retrieve, API-specific formats
# search books, retrieve books, parse API responses
class OpenLibraryClient(BaseAPIClient):
    def __init__(self, email: str = email):
        headers = {
            "User-Agent": f"BookExplorer ({email})"
        } 

        super().__init__(
            base_url = "https://openlibrary.org",
            headers=headers
        )

    def search_books(self, title: str, page: int = 5) -> list[Book]:
        # Pre-define parameters for GET request
        params = {
            "q": title,
            "fields": "title,author_name,key,first_publish_year,isbn",
            "limit": page
        }

        # Run the GET request
        payload = self.get("/search.json",params)    # Returns in JSON format
        raw_books = payload.get("docs", [])

        return [Book.from_api_response(book) for book in raw_books]
