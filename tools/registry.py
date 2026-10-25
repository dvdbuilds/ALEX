from tools.maths import calculate, CALCULATE_TOOL
from tools.notes import save_note, SAVE_NOTE_TOOL

TOOLS = [CALCULATE_TOOL, SAVE_NOTE_TOOL]


def run_tool(name, arguments):
    if name == "calculate":
        return calculate(arguments["a"], arguments["b"], arguments["operation"])
    elif name == "save_note":
        return save_note(arguments["text"])
    return "Error: unknown tool " + name

    
