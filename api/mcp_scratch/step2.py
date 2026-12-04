import asyncio
from pathlib import Path
from langchain.mcp import MCPAdapter


async def main() -> None:
    async with MCPAdapter(target=Path("math_server.py")) as mcp:
        tools = await mcp.list_tools()  # MCP tools
        for tool in tools:
            print(tool.name)

if __name__ == "__main__":
    asyncio.run(main())