import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

MCP_SERVERS = {
    "calculator": StdioServerParameters(command="python", args=["mcp_servers/calculator_server.py"]),
    "fetch": StdioServerParameters(command="uvx", args=["mcp-server-fetch"]),
}

TOOL_OWNERS = {}   # which server owns which tool, e.g. {"evaluate": "calculator"}


async def _list_tools(server):
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.list_tools()
            return result.tools


async def _call_tool(server, name, arguments):
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool(name, arguments)
            return result.content[0].text


def load_mcp_tools():
    menu = []
    for server_name, server in MCP_SERVERS.items():
        tools = asyncio.run(_list_tools(server))
        for tool in tools:
            TOOL_OWNERS[tool.name] = server_name
            menu.append({
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.input_schema,
                },
            })
    return menu


def call_mcp_tool(name, arguments):
    server_name = TOOL_OWNERS[name]
    server = MCP_SERVERS[server_name]
    return asyncio.run(_call_tool(server, name, arguments))