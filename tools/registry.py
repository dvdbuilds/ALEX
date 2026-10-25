from tools.notes import save_note, SAVE_NOTE_TOOL
from mcp_bridge import load_mcp_tools, call_mcp_tool, TOOL_OWNERS

TOOLS = [SAVE_NOTE_TOOL] + load_mcp_tools()


def run_tool(name, arguments):
    if name == "save_note":
        return save_note(arguments["text"])
    elif name in TOOL_OWNERS:
        return call_mcp_tool(name, arguments)
    return "Error: unknown tool " + name