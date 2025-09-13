import requests
import os
from dotenv import load_dotenv
load_dotenv()

# utils functions
def get_natural_gas():
    """
    Fetches Natural Gas data from AlphaVantage API.
    Requires ALPHAVANTAGE_API_KEY in .env file.
    """
    params = {
        "function": "NATURAL_GAS",
        "apikey": os.getenv("ALPHAVANTAGE_API_KEY")
    }

    response = requests.get("https://www.alphavantage.co/query/", params=params)
    response.raise_for_status()
    data = response.json()

    if "Error Message" in data:
        raise Exception(data["Error Message"])

    return data