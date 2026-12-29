import os
from dotenv import load_dotenv
#from models import Book

load_dotenv()

email = os.getenv("EMAIL")
print(email)