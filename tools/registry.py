from tools.maths import calculate, CALCULATE_TOOL

TOOLS = [CALCULATE_TOOL]


def run_tool(name, arguments):
    if name == "calculate":
        return calculate(arguments["a"], arguments["b"], arguments["operation"])
    return "Error: unknown tool " + name