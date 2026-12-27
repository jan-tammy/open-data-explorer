import pytest
from models import Book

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
    assert Book(isbn).is_valid_isbn() is True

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
])
def test_invalid_isbn(isbn):
    assert Book(isbn).is_valid_isbn() is False