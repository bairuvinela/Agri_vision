
import requests
import time
from requests.exceptions import ReadTimeout, RequestException
from config import DATA_API_KEY

RESOURCE_ID = "9ef84268-d588-465a-a308-a864a43d0070"

BASE_URL = f"https://api.data.gov.in/resource/{RESOURCE_ID}"


def fetch_crop_data(crop):

    if not DATA_API_KEY:
        raise RuntimeError("DATA_API_KEY is not configured")

    params = {
        "api-key": DATA_API_KEY,
        "format": "json",
        "limit": 10,
        "offset": 0,
         "filters[state.keyword]": "Telangana",
        "filters[commodity]": crop.strip()
    }

    for attempt in range(1, 4):

        try:
            print(f"\nAPI request attempt: {attempt}")

            response = requests.get(
                BASE_URL,
                params=params,
                timeout=(10, 90)
            )

            print("API Status:", response.status_code)

            response.raise_for_status()

            data = response.json()

            if not isinstance(data, dict):
                raise ValueError("Invalid API response format")

            records = data.get("records", [])

            if not isinstance(records, list):
                raise ValueError("Invalid records format")

            print("Records received:", len(records))

            return records

        except ReadTimeout:
            print(f"API timed out on attempt {attempt}")

            if attempt == 3:
                raise RuntimeError(
                    "Data.gov.in is taking too long to respond. "
                    "Please try again later."
                )

            time.sleep(3 * attempt)

        except RequestException as e:
            print("API request failed:", str(e))

            if attempt == 3:
                raise RuntimeError(
                    f"Unable to connect to Data.gov.in: {e}"
                )

            time.sleep(3 * attempt)

        except ValueError as e:
            raise RuntimeError(
                f"Invalid API response: {e}"
            )

    return []
