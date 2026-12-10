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
#    Fetch country data from the REST Countries API.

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
#    Extract country information into a list of dictionaries.

    records = []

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

        # Extract region and population
        region = country.get("region", "N/A")
        population = country.get("population", 0)

        record = {
            "name": name,
            "capital": capital,
            "region": region,
            "population": population
        }

        records.append(record)

    return records


def display_results(results):
#    Display country information in a readable format.

    if not results:
        print("No countries found.")
        return

    print("\n" + "-" * 65)

    for country in results:
        print(
            f"{country['name']} — "
            f"Capital: {country['capital']} | "
            f"Region: {country['region']} | "
            f"Population: {country['population']:,}"
        )

    print("-" * 65)


def search_by_name(countries):
#    Search countries using a partial name match.

    search_term = input("Search: ").strip().lower()

    if not search_term:
        print("Please enter a country name.")
        return

    matches = [
        country for country in countries
        if search_term in country["name"].lower()
    ]

    display_results(matches)


def filter_by_region(countries):
#    Filter countries by region and sort by population.

    region_name = input("Enter region: ").strip().lower()

    if not region_name:
        print("Please enter a region.")
        return

    matches = [
        country for country in countries
        if country["region"].lower() == region_name
    ]

    # Sort countries by population, largest first
    matches.sort(
        key=lambda country: country["population"],
        reverse=True
    )

    display_results(matches)


def main():
#    Run the Country Explorer application.

    # Fetch country data
    data = fetch_data()

    if data is None:
        return

    # Process JSON data
    countries = process_data(data)

    if not countries:
        print("No country data was returned by the API.")
        return

    print(f"\nSuccessfully loaded {len(countries)} countries.")

    # Interactive menu
    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search_by_name(countries)

        elif choice == "2":
            filter_by_region(countries)

        elif choice == "3":
            print("Thank you for using Country Explorer!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
"""




import requests
import os
import csv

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

    country_list = data.get("data", {}).get("objects", [])

    for country in country_list:

        # Extract country name
        names = country.get("names") or {}

        name = (
            names.get("common")
            or names.get("official")
            or "Unknown"
        )

        # Extract capital
        capitals = country.get("capitals") or []

        if capitals:
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        # Extract region and population
        region = country.get("region") or "N/A"
        population = country.get("population", 0)

        record = {
            "name": name,
            "capital": capital,
            "region": region,
            "population": population
        }

        records.append(record)

    return records


def clean_data(countries):
    """Clean country records and remove invalid data."""

    cleaned_records = []

    for country in countries:

        # Clean country name
        name = str(country.get("name") or "").strip()

        # Remove records without a valid country name
        if not name or name.lower() in ("unknown", "n/a", "none"):
            continue

        # Clean capital
        capital = str(country.get("capital") or "").strip()

        if not capital or capital.lower() in ("n/a", "none"):
            capital = "Unknown"

        # Clean region
        region = str(country.get("region") or "").strip()

        if not region or region.lower() in ("n/a", "none"):
            region = "Unknown"

        # Clean population
        raw_population = country.get("population")

        if isinstance(raw_population, bool):
            continue

        try:
            population = int(str(raw_population).strip())

            if population < 0:
                continue

        except (ValueError, TypeError):
            continue

        # Create cleaned country dictionary
        cleaned_country = {
            "name": name,
            "capital": capital,
            "region": region,
            "population": population
        }

        cleaned_records.append(cleaned_country)

    return cleaned_records


def export_to_csv(countries, filename="countries.csv"):
    """Export cleaned country records to a CSV file."""

    if not countries:
        print("No valid country data available to export.")
        return False

    fieldnames = [
        "name",
        "capital",
        "region",
        "population"
    ]

    try:
        with open(
            filename,
            mode="w",
            newline="",
            encoding="utf-8"
        ) as csv_file:

            writer = csv.DictWriter(
                csv_file,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(countries)

        print(f"\nSuccessfully exported {len(countries)} countries!")
        print(f"File saved as: {filename}")

        return True

    except (OSError, csv.Error) as e:
        print(f"Error exporting CSV file: {e}")
        return False


def display_results(results):
    """Display country information in a readable format."""

    if not results:
        print("No countries found.")
        return

    print(f"\nFound {len(results)} countries:")
    print("\n" + "-" * 65)

    for country in results:
        print(
            f"{country['name']} — "
            f"Capital: {country['capital']} | "
            f"Region: {country['region']} | "
            f"Population: {country['population']:,}"
        )

    print("-" * 65)


def search_by_name(countries):
    """Search countries using a partial name match."""

    search_term = input("Search: ").strip().lower()

    if not search_term:
        print("Please enter a country name.")
        return

    matches = [
        country for country in countries
        if search_term in country["name"].lower()
    ]

    display_results(matches)


def filter_by_region(countries):
    """Filter countries by region and sort by population."""

    region_name = input("Enter region: ").strip().lower()

    if not region_name:
        print("Please enter a region.")
        return

    matches = [
        country for country in countries
        if country["region"].lower() == region_name
    ]

    if not matches:
        print("No countries found in that region.")

        regions = sorted({
            country["region"]
            for country in countries
            if country["region"] != "N/A"
        })

        print("Available regions:")
        for region in regions:
            print(f"- {region}")

        return

    # Sort countries by population, largest first
    matches.sort(
        key=lambda country: country["population"],
        reverse=True
    )

    display_results(matches)


def main():
    """Run the Country Explorer application."""

    # Fetch country data
    data = fetch_data()

    if data is None:
        return

    # Process JSON data
    countries = process_data(data)

    if not countries:
        print("No country data was returned by the API.")
        return

    print(f"\nSuccessfully loaded {len(countries)} countries.")

    # Interactive menu
    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Export cleaned data to CSV")
        print("4. Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            search_by_name(countries)

        elif choice == "2":
            filter_by_region(countries)

        elif choice == "3":
            cleaned_countries = clean_data(countries)

            print(
                f"\nOriginal records: {len(countries)}"
            )
            print(
                f"Cleaned records: {len(cleaned_countries)}"
            )
            print(
                f"Removed records: "
                f"{len(countries) - len(cleaned_countries)}"
            )

            export_to_csv(cleaned_countries)

        elif choice == "4":
            print("Thank you for using Country Explorer!")
            break

        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
