# Methods that can be done with our Book object
# 1. Search & Save
# 2. Save
# 3. Edit/Update (maybe)
# 4. Delete

from models import Book
from api_client import OpenLibraryClient
from dotenv import load_dotenv
import os

load_dotenv()


# Composition: BookService creates and owns an OpenLibraryClient instance.
class BookService:
    def __init__(self):
        self.books = {}
        email = os.getenv("EMAIL")
        self.client = OpenLibraryClient(email)

    def search_books(self, title: str) -> list[Book]:
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or whitespace.")

        return self.client.search_books(title)

    def save_book(
            self, 
            index : int,                  # Enter number user enters to select which book to save
            searched_books : list[Book]   # the list of Book objects from the Search results.
    ) -> str:
        """Saves user-selected Book object in a dictionary."""
        if not (1 <= index <= len(searched_books)):
            raise IndexError("Invalid book selection.")
        
        chosen_book = searched_books[index-1]
        book_key = chosen_book.book_id
        if book_key in self.books:
            return "Book already exists."

        self.books[book_key] = chosen_book
        return "Book saved successfully."

    def display_books(self) -> dict[str, Book]:
        if not self.books:
            return "No books saved."

        return self.books

    def delete_book(self, key: str) -> str:
        """Deletes a book from saved collection of books."""

        #check if dict is empty
        if not self.books:
            return "No books saved."

        removed_book = self.books.pop(key, None)

        if removed_book is None:
            return f"Book with ID '{key}' not found."
        
        return "Successfully deleted."

    def get_book(self, key):
        if not self.books:
            return "No books saved."

        return self.books[key]