import os
from dotenv import load_dotenv

load_dotenv()

DATA_API_KEY = os.getenv("DATA_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")