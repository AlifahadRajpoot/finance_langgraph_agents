from langchain_core.tools import tool
from utils.gdp_utils import get_gdp_data

@tool
def gdp_tool(country_code: str):
    """
    Retrieves GDP growth rate data from IMF API for a given country code.
    Example: gdp_tool("US") → Returns U.S. GDP growth rate.
    """
    try:
        result = get_gdp_data(country_code)
        if "error" in result:
            return f"Error: {result['error']}"
        return result
    except Exception as e:
        return f"Error: {str(e)}"