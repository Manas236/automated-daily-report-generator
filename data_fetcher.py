import csv
import requests
from bs4 import BeautifulSoup
import json
import os

class DataFetcher:
    """
    A class to fetch data from various sources: CSV and web scraping.
    SQLite functionality has been removed as requested.
    """

    def fetch_from_csv(self, filepath: str) -> list:
        """
        Fetches data from a local CSV file.

        Args:
            filepath: The path to the CSV file.

        Returns:
            A list of dictionaries, where each dictionary represents a row.
        """
        data = []
        try:
            with open(filepath, mode='r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    data.append(row)
        except FileNotFoundError:
            print(f"Error: CSV file not found at {filepath}")
        except Exception as e:
            print(f"Error fetching data from CSV {filepath}: {e}")
        return data

    def fetch_from_web(self, url: str, selector: str) -> str:
        """
        Scrapes data from a simple, static webpage using CSS selectors.

        Args:
            url: The URL of the webpage.
            selector: The CSS selector to target the desired element(s).

        Returns:
            The text content of the first matching element, or an empty string if not found or error.
        """
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)
            soup = BeautifulSoup(response.content, 'html.parser')
            element = soup.select_one(selector)
            if element:
                return element.get_text(strip=True)
            else:
                print(f"Warning: Element with selector '{selector}' not found on {url}")
                return ""
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data from URL {url}: {e}")
            return ""
        except Exception as e:
            print(f"An unexpected error occurred during web scraping {url}: {e}")
            return ""

def load_config(config_path: str) -> dict:
    """
    Loads configuration from a JSON file.

    Args:
        config_path: The path to the JSON configuration file.

    Returns:
        A dictionary containing the configuration.
    """
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        return config
    except FileNotFoundError:
        print(f"Error: Configuration file not found at {config_path}")
        return {}
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from {config_path}")
        return {}
    except Exception as e:
        print(f"An unexpected error occurred while loading config {config_path}: {e}")
        return {}

if __name__ == '__main__':
    # Example Usage (assuming a dummy config.json exists)

    # Create a dummy config.json for demonstration
    dummy_config_content = {
        "csv_source": {
            "filepath": "dummy_sales.csv",
            "description": "Daily Sales Figures"
        },
        "web_source": {
            "url": "https://www.example.com", # Replace with a real static page if testing
            "selector": "h1",
            "description": "Website Main Title"
        }
    }

    try:
        with open("config.json", "w") as f:
            json.dump(dummy_config_content, f, indent=4)
    except Exception as e:
        print(f"Could not create dummy config.json: {e}")


    # Create dummy CSV for demonstration
    try:
        with open("dummy_sales.csv", "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["product", "quantity", "revenue"])
            writer.writerow(["Widget A", "150", "750.00"])
            writer.writerow(["Gadget B", "75", "375.00"])
    except Exception as e:
        print(f"Could not create dummy_sales.csv: {e}")

    fetcher = DataFetcher()
    config = load_config("config.json")

    if config:
        print("--- Fetching Data ---")

        # Fetch from CSV
        if "csv_source" in config:
            csv_data = fetcher.fetch_from_csv(config["csv_source"]["filepath"])
            print(f"\n{config['csv_source'].get('description', 'CSV Data')}:")
            if csv_data:
                for row in csv_data:
                    print(row)
            else:
                print("No data fetched.")

        # Fetch from Web
        if "web_source" in config:
            web_data = fetcher.fetch_from_web(config["web_source"]["url"], config["web_source"]["selector"])
            print(f"\n{config['web_source'].get('description', 'Web Scraped Data')}:")
            if web_data:
                print(web_data)
            else:
                print("No data fetched.")

    else:
        print("Configuration not loaded. Cannot fetch data.")

    # Clean up dummy files (optional)
    try:
        os.remove("config.json")
        os.remove("dummy_sales.csv")
    except OSError as e:
        print(f"Error removing dummy files: {e}")