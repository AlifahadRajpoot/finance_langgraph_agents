from langchain_experimental.utilities import PythonREPL
from typing import Annotated
from langchain_core.tools import tool
import matplotlib

repl = PythonREPL()
@tool
def python_repl_tool(code:Annotated[str,"Python code to run (math, data, CSVs, charts)."]):
    
    """
    Executes Python code for tasks like:
    - Data cleaning
    - Generating CSV files
    - Creating charts and plots (saved in ./data folder)
    - Performing calculations

    Notes:
    - Always save plots in .data folder, not sandbox paths.
    - If arrays have unequal lengths, handle missing values with 0 or averages.
    - Example:
        from matplotlib import pyplot as plt
        plt.plot([1,2,3,4])
        plt.savefig(".data/plot.png")
    """
    try:
        matplotlib.use("agg")
        result = repl.run(code)
    except Exception as e:
        return f"Error: {e}"
    return f"Executed successfully:\n{code}\nOutput:\n{result}"