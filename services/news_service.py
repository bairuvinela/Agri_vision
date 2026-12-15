
import os
import requests

from dotenv import load_dotenv

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

load_dotenv(os.path.join(BASE_DIR, ".env"))


def fetch_news():

    api_key = os.getenv("NEWS_API_KEY")

    if not api_key:
        raise Exception("NewsAPI key is missing")

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": "agriculture AND India farming",
        "sortBy": "publishedAt",
        "pageSize": 6,
        "apiKey": api_key
    }

    response = requests.get(
        url,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    if data.get("status") != "ok":
        raise Exception("Unable to fetch agriculture news")

    return data.get("articles", [])
