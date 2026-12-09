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



""" import requests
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
"""




import requests
import os

API_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"


def fetch_data():
    """Fetch country data from the REST Countries API."""

    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    if not api_key:
        print("Error: API key is missing.")
        return None

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    try:
        response = requests.get(
            API_URL,
            headers=headers,
            timeout=10
        )

        if response.status_code != 200:
            print(f"Error: Status code {response.status_code}")
            return None

        print("API connection successful!")

        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"Error: Could not connect to API. {e}")
        return None

    except ValueError:
        print("Error: Invalid JSON response.")
        return None


def process_data(data):
    """Extract country information into a list of dictionaries."""

    records = []

    # Get the list of countries from the API response
    country_list = data.get("data", {}).get("objects", [])

    for country in country_list:

        # Extract country name
        names = country.get("names", {})

        name = (
            names.get("common")
            or names.get("official")
            or "Unknown"
        )

        # Extract capital
        capitals = country.get("capitals", [])

        if capitals:
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        # Extract region
        region = country.get("region", "N/A")

        # Extract population
        population = country.get("population", 0)

        # Create a dictionary for each country
        record = {
            "name": name,
            "capital": capital,
            "region": region,
            "population": population
        }

        # Add dictionary to the list
        records.append(record)

    return records


def display_results(results):
    """Display processed country information."""

    if not results:
        print("No country data available.")
        return

    print("\n=== Country Data ===")
    print(f"Total countries loaded: {len(results)}")
    print("-" * 60)

    for country in results:
        print(
            f"{country['name']} — "
            f"Capital: {country['capital']} | "
            f"Region: {country['region']} | "
            f"Population: {country['population']:,}"
        )


def main():
    # Step 1: Fetch API data
    data = fetch_data()

    if data is None:
        return

    # Step 2: Process JSON data
    records = process_data(data)

    # Step 3: Display processed results
    display_results(records)


if __name__ == "__main__":
    main()