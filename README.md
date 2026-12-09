# Country Explorer

Country Explorer is a Python command-line application that retrieves country information from the REST Countries API. Users can search for countries by name, filter countries by region, and view matching countries sorted by population.

## API

This project uses the REST Countries (https://api.restcountries.com/countries/v5) API.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/andreyctd/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set your API key as an environment variable:

export RESTCOUNTRIES_API_KEY="YOUR_API_KEY"

Replace YOUR_API_KEY with your actual API key. Never commit your API key to GitHub.

## Usage

```bash
python main.py
```

When the program starts, it connects to the REST Countries API, retrieves country information, and processes the JSON response.

After loading the data, the Country Explorer menu appears:

=== Country Explorer ===
1. Search by name
2. Filter by region
3. Quit

Enter a menu option to interact with the application.

## CLI Interactions

Search by name — Enter a country name or part of a country name to find matching countries. For example, searching for United returns matching country names containing that word.

Filter by region — Enter a region name, such as Europe, Asia, or Africa, to display countries in that region. Matching countries are sorted by population, from largest to smallest.

Quit — Enter 3 to exit the application.

The application also handles missing API keys, connection errors, invalid API responses, empty searches, and invalid menu selections.