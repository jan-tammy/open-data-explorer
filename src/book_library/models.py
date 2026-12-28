# define the Book class and its attributes
from typing import Any


class Book:
    """Class for keeping track of Book item."""
    def __init__(
            self,
            title: str, 
            author: str,
            year: int | None = None, 
            isbn: str | None = None,
            book_id:str = " "
        ):
        self.title = title
        self.author = author
        self.year = year
        self.isbn = isbn
        self.book_id = book_id
    
    # get description instance method: return formatted description of the book
    def get_description(self) -> str:
        """Return a formatted description of the book."""
        if self.year is not None:
            return f"{self.title} by {self.author} ({self.year})"
        return f"{self.title} by {self.author}"

    # from api response class method: construct from API dictionary
    #notes: author_name is a list, isbn is a list, key contains a path like '/works/abcd' so should extract identifier
    @classmethod
    def from_api_response(cls, api_data: dict[str, Any]) -> "Book":
        """Construct a Book object from an Open Library API response"""

        # Author names and ISBN is returned as lists, so grab the first ones
        authors = api_data.get("author_name")
        author = authors[0] if authors else "Unknown"

        isbns = api_data.get("isbn")
        isbn = isbns[0] if isbns else None

        #strip '/works/' prefix for key
        raw_key = api_data.get("key", "")

        if not isinstance(raw_key, str) or not raw_key.startswith("/works/"):
            raise ValueError("Invalid book ID in API response.")

        book_id = raw_key.removeprefix("/works/")

        if not book_id:
            raise ValueError("Invalid book ID in API response.")
        
        # Validate title
        title = api_data.get("title")

        if not isinstance(title, str) or not title.strip():
            raise ValueError("API response is missing a valid title.")
        
        return cls(
            title = title,
            author = author,
            year = api_data.get("first_publish_year"),
            isbn = isbn,
            book_id = book_id
        )
    
    # ISBN validity: static method
    @staticmethod
    def is_valid_isbn(isbn: str | None) -> bool:
        """Checks whether an ISBN is valid"""
        if not isinstance(isbn, str):
            return False
        
        # Normalize
        _isbn = isbn.strip().replace("-","").replace(" ","").upper()

        if not _isbn:
            return False

        # length and ASCII characters only
        if len(_isbn) not in (10,13) or not _isbn.isascii():
            return False

        # ISBN-10
        if len(_isbn) == 10:
            if not _isbn[:9].isdigit():
                return False
            
            _sum = 0
            for i in range(9):
                _sum += int(_isbn[i]) * (10-i)

            if _isbn[9] == "X":
                _sum += 10 
            elif _isbn[9].isdigit():
                _sum += int(_isbn[9])
            else:
                return False

            return _sum % 11 == 0

            
        # ISBN-13
        if not _isbn.isdigit() or not _isbn.startswith(("978","979")):
            return False

        _sum = 0
        for i in range(13):
            weight = 1 if i%2==0 else 3
            _sum += int(_isbn[i]) * weight

        return _sum % 10 == 0

    # Calculate publication decade: property
    @property
    def publication_decade(self) -> str | None:
        if self.year is None:
            return None
        
        decade = (self.year // 10) * 10
        return f"{decade}s" 

    # __str__(): dunder method; turn API response to human readable representation
    def __str__(self) -> str:
        return self.get_description()

    # __eq__(): dunder method: compare books by ID
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Book):
            return NotImplemented
        
        return self.book_id == other.book_id

    # Add type annotations to every method

raw_json = {
    "title": "The Hobbit",
    "author_name": ["J. R. R. Tolkien"],
    "first_publish_year": None,
    "isbn": ["9780618968633"],
    "key": "/works/OL27448W"
}

book1 = Book(
        title="The Hunger Games",
        author="Suzanne Collins",
        year = 2008,
        isbn="9789953879857",
        book_id="OL5735363W"
    )
#print(book1.get_description())

book2 = Book(
        title="Unknown Book",
        author="Unknown Author",
        year=None,
        isbn=None,
        book_id="OL123456W"
    )

print(book1 == "The Hunger Games")