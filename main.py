""" import requests
import os

# API_URL = "https://your-api-url-here.com"  # Replace with your chosen API endpoint
API_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"


def fetch_data():
#    Fetch data from the API. Returns the raw JSON response, or an empty list on failure.
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def process_data(data):
#    Extract and transform the fields you need. Returns a list of dictionaries.
    pass


def display_results(results):
#    Print results to the terminal in a readable format.
    pass


def main():
    data = fetch_data()
    if not data:
        return

    records = process_data(data)
    display_results(records)


if __name__ == "__main__":
    main()
"""



import requests
import os

API_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"


def fetch_data():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    if not api_key:
        print("API key is missing.")
        return None

    headers = {"Authorization": f"Bearer {api_key}"}

    try:
        response = requests.get(API_URL, headers=headers, timeout=10)

        if response.status_code != 200:
            print(f"Error: Status code {response.status_code}")
            return None

        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None


def main():
    data = fetch_data()

    if data:
        print("API connection successful!")


if __name__ == "__main__":
    main()