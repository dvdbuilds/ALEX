from mcp.server.mcpserver import MCPServer
from simpleeval import simple_eval

mcp = MCPServer("calculator")


@mcp.tool()
def evaluate(expression: str) -> str:
    """Calculate a maths expression exactly, like '2400 * 17.5 / 100' or '(3 + 4) ** 2'.
    Use this for ALL arithmetic. Pass the whole calculation in one go."""
    try:
        return str(simple_eval(expression))
    except Exception as e:
        return "Error: " + str(e)


if __name__ == "__main__":
    mcp.run(transport="stdio")