from langchain_core.tools import tool
from utils.alpha_utils import get_natural_gas

@tool
def alpha_vantage_tool():
    """
    Fetches historical Natural Gas prices from Alpha Vantage API.
    Use this tool when the user requests Natural Gas or energy market data.
    """
    try:
        result = get_natural_gas()
        return result
    except Exception as e:
        return f"Error: {e}"