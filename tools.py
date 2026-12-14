from langchain.tools import tool
from datetime import datetime
import ast
import operator


# TOOL 1: Calculator

@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression containing numbers and basic arithmetic operators."""

    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg
    }

    def calculate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:
            left = calculate(node.left)
            right = calculate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 10:
                raise ValueError("Exponent too large")

            result = allowed_operators[type(node.op)](left, right)

            if abs(result) > 1e100:
                raise ValueError("Result too large")

            return result

        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](
                calculate(node.operand)
            )

        raise ValueError("Unsupported expression")

    try:
        tree = ast.parse(expression, mode="eval")
        result = calculate(tree.body)
        return str(result)

    except Exception:
        return "Invalid mathematical expression"


# TOOL 2: Date and Time

@tool
def get_current_datetime() -> str:
    """Get the current date and time from the computer."""

    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


# TOOL 3: Text Analysis

@tool
def analyze_text(text: str) -> str:
    """Count the number of words and characters in the given text."""

    words = len(text.split())
    characters = len(text)

    return (
        f"Total words: {words}\n"
        f"Total characters: {characters}"
    )