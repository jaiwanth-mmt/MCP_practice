import asyncio
from mcp.server import Server
from tools import TOOLS

server = Server(name="Arithmertic-MCP_Server")

for  tool_name , tool_def in TOOLS.items():
    server.add_tool(tool_def)

async def main():
    print("Starting Aritmetic MCP Server")
    await server.run()

if __name__ == "__main__":
    asyncio.run(main())