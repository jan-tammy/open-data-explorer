# test for initializing and search books
# Testing search_books()
# 1. A valid title: verify that the client is called and its results are returned.
# 2. An empty title: verify that a ValueError is raised.
# 3. A whitespace-only title: verify that a ValueError is raised.
# 4. An API client failure: verify that the error isn't silently swallowed.

#By mocking external API calls using unittest
