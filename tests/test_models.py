import pytest
from book_library.models import Book

# Fixtures
@pytest.fixture
def sample_book():
    """Create a sample Book object for testing"""
    return Book(
        title="The Hunger Games",
        author="Suzanne Collins",
        year = 2008,
        isbn="9789953879857",
        book_id="OL5735363W"
    )

@pytest.fixture
def book_without_year():
    return Book(
        title="Unknown Book",
        author="Unknown Author",
        year=None,
        isbn=None,
        book_id="OL123456W"
    )

# Test Initialization
def test_book_initialization(sample_book):
    assert sample_book.title == "The Hunger Games"
    assert sample_book.author == "Suzanne Collins"
    assert sample_book.year == 2008
    assert sample_book.isbn == "9789953879857"
    assert sample_book.book_id == "OL5735363W"



# Test get_description()
def test_get_description(sample_book):
    assert sample_book.get_description() == (
        "The Hunger Games by Suzanne Collins (2008)"
    )

def test_get_description_without_year(book_without_year):
    assert book_without_year.get_description() == (
        "Unknown Book by Unknown Author"
    )



# Test from_api_response()
# valid API data
def test_from_api_response():
    """Testing function on valid API data"""
    api_data = {
        "title":"The Hunger Games",
        "author_name": ["Suzanne Collins"],
        "first_publish_year" : 2008,
        "isbn": ["9789953879857"],
        "key": "/works/OL5735363W"
    }

    book = Book.from_api_response(api_data)

    assert isinstance(book, Book)
    assert book.title == "The Hunger Games"
    assert book.author == "Suzanne Collins"
    assert book.year == 2008
    assert book.isbn == "9789953879857"
    assert book.book_id == "OL5735363W"

# Missing author and isbn
def test_from_api_response_missing_author_and_isbn():
    api_data = {
        "title" : "The Hunger Games",
        "key" : "/works/OL5735363W"
    }

    book = Book.from_api_response(api_data)

    assert book.author == "Unknown"
    assert book.year is None
    assert book.isbn is None 

# Missing title
def test_from_api_response_missing_title():
    api_data = {
        "author_name" : "Suzanne Collins",
        "key" : "/works/OL5735363W"
    }

    with pytest.raises(ValueError):
        Book.from_api_response(api_data)

# invalid key
def test_from_api_response_invalid_key():
    api_data = {
        "title" : "The Hunger Games",
        "key" : "/authors/OL1394359A"
    }

    with pytest.raises(ValueError):
        Book.from_api_response(api_data)


# Test is_valid_isbn()
@pytest.mark.parametrize("isbn", [
    "0306406152",         # plain ISBN-10
    "0-306-40615-2",      # hyphens
    " 0 306 40615 2 ",    # spaces
    "080442957X",         # X check digit
    "080442957x",         # lowercase x
    "9780306406157",      # 978 prefix
    "979-10-90636-07-1",  # 979 prefix
])

def test_valid_isbn(isbn):
    assert Book.is_valid_isbn(isbn) is True

@pytest.mark.parametrize("isbn",[
    "",                   # empty
    "030640615",          # 9 characters
    "03064061521",        # 11 characters
    "0306406153",         # wrong ISBN-10 check digit
    "9780306406158",      # wrong ISBN-13 check digit
    "X306406152",         # X in the wrong place
    "030640615A",         # letter as check digit
    "030640615²",         # non-ASCII digit
    "9770306406158",      # correct checksum, wrong prefix
    "978030640615X",      # X in ISBN-13
    None                  # Missing ISBN    
])

def test_invalid_isbn(isbn):
    assert Book.is_valid_isbn(isbn) is False


# Test publication_decade()

def test_publication_decade(sample_book):
    assert sample_book.publication_decade == "2000s"

def test_publication_decade_none(book_without_year):
    assert book_without_year.publication_decade is None

# Test __str__()
def test_string_representation(sample_book):
    assert str(sample_book) == (
        "The Hunger Games by Suzanne Collins (2008)"
    )

def test_string_representation_without_year(book_without_year):
    assert str(book_without_year) == (
        "Unknown Book by Unknown Author"
    )


# Test equal books
def test_equal_books():
    book1 = Book("Book A","Author A", 2021, None, "OL5735363W")
    book2 = Book("Book B","Author B", 2024, None, "OL5735363W")

    assert book1 == book2


def test_unequal_books():
    book1 = Book("Book A","Author A", 2021, None, "OL5735363W")
    book2 = Book("Book B","Author B", 2024, None, "OL123456W")

    assert book1 != book2

def test_equality_with_non_book_object(sample_book):
    assert sample_book != "The Hunger Games"