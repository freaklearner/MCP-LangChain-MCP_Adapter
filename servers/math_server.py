from mcp.server.fastmcp import FastMCP

math_server = FastMCP("math")


@math_server.tool()
def add(a: int, b: int) -> float:
    """Add two numbers"""
    return a + b


@math_server.tool()
def subtract(a: int, b: int) -> float:
    """Subtract two numbers"""
    return a - b


@math_server.tool()
def multiply(a: int, b: int) -> float:
    """Multiply two numbers"""
    return a * b


@math_server.tool()
def divide(a: int, b: int) -> float:
    """Divide two numbers"""
    return a / b


if __name__ == "__main__":
    math_server.run(transport="stdio")
