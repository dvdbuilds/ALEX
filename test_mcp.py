import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

server = StdioServerParameters(command="python", args=["mcp_servers/calculator_server.py"])


async def main():
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            for tool in tools.tools:
                print("TOOL:", tool.name)
                print("DESCRIPTION:", tool.description)
                print("MENU:", tool.input_schema)

            result = await session.call_tool("evaluate", arguments={"expression": "2400 * 17.5 / 100"})
            print("RESULT:", result.content[0].text)


asyncio.run(main())