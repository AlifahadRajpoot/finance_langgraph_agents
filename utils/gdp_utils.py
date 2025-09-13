import requests
from dotenv import load_dotenv
load_dotenv()

#utils functions


def get_gdp_data(country_code: str):
    """
    Fetch GDP growth data from IMF API for the given country code.
    """
    response = requests.get("https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH")
    response.raise_for_status()
    data = response.json()

    values = data.get("values", {}).get("NGDP_RPCH", {})
    if not values:
        return {"error": "GDP dataset not available from IMF API."}

    country_data = values.get(country_code.upper())
    if not country_data:
        return {"error": f"No GDP data found for country code {country_code}."}

    return {"country": country_code.upper(), "gdp_data": country_data}