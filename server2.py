from mcp.server import FastMCP
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
 



# Create an MCP server
mcp2 = FastMCP("MCP2")
logger.info("created")



# # Add an addition tool
# @mcp.tool()
# def add(a: int, b: int) -> int:
#     """
#     Add two integer numbers together and return their sum.
    
#     This function takes two integer parameters and performs addition operation,
#     returning the result as an integer.
    
#     Args:
#         a (int): The first integer to be added
#         b (int): The second integer to be added
        
#     Returns:
#         int: The sum of the two input integers
#     """
#     return a + b

#Subtraction Tool
@mcp2.tool()
def subtract(a, b):
    """
    Subtracts the second number from the first number.
    
    Args:
        a (float): The first number
        b (float): The number to subtract
        
    Returns:
        float: The result of a - b
    """
    return a - b

# # Multiplication Tool
# @mcp.tool()
# def multiply(a, b):
#     """
#     Multiplies two numbers together.
    
#     Args:
#         a (float): The first number
#         b (float): The second number
        
#     Returns:
#         float: The product of a * b
#     """
#     return a * b


# if __name__ == "__main__":
#     mcp.run(transport="sse")
 