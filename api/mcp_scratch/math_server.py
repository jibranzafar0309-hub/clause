from fastmcp import FastMCP


mcp = FastMCP(name="math-server")

@mcp.tool
def add(a: int, b: int) -> int:
    return a + b

@mcp.tool
def jibran(a: int, b: int, c: int) -> int:
    return a + b + c

if __name__ == "__main__":
    mcp.run()