from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("MCP2")


# Add an addition tool
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers together and return the result"""
    return a * b

