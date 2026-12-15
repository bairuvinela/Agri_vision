import requests
from config import NEWS_API_KEY

def fetch_news():

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": "agriculture AND India farming",
        "sortBy": "publishedAt",
        "pageSize": 6,
        "apiKey": NEWS_API_KEY
    }

    try:

        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        return data.get("articles", [])

    except requests.RequestException as e:

        print("News API Error:", e)
        return []

    except ValueError:

        print("Invalid news response")
        return []