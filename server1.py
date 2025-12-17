from mcp.server import FastMCP
import logging
from starlette.responses import JSONResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
 



# Create an MCP server
mcp1 = FastMCP("MCP1")
logger.info("created")



# Add an addition tool
@mcp1.tool()
def add(a: int, b: int) -> int:
    """
    Add two integer numbers together and return their sum.
    
    This function takes two integer parameters and performs addition operation,
    returning the result as an integer.
    
    Args:
        a (int): The first integer to be added
        b (int): The second integer to be added
        
    Returns:
        int: The sum of the two input integers
    """
    return a + b


async def list_tools(request):
    # Access the tools registry from the FastMCP instance
    # The exact attribute name might vary based on FastMCP implementation
    #tools = [tool_name for tool_name in mcp1.tools.keys()]  # Adjust based on actual attribute name
    return JSONResponse({"tools": "test"})

# if __name__ == "__main__":
#     mcp.run(transport="sse")
 