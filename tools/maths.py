def calculate(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a-b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return "Error: division by zero"
        return a / b
    else:
        return "Error: unknown operation " + operation

CALCULATE_TOOL = {
    "type": "function",
    "function": {
        "name": "calculate",
        "description": "Do exact arithmetic on two numbers. Use this for any maths instead of calculating in your head.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "number", "description": "The first number"},
                "b": {"type": "number", "description": "The second number"},
                "operation": {
                    "type": "string",
                    "enum": ["add", "subtract", "multiply", "divide"],
                    "description": "What to do with the two numbers",
                },
            },
            "required": ["a", "b", "operation"],
        },
    },
}