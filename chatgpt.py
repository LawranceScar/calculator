import ast
import operator

operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow
}

def evaluate(node):
    if isinstance(node, ast.Constant):
        return node.value
    elif isinstance(node, ast.BinOp):
        left = evaluate(node.left)
        right = evaluate(node.right)
        op = operators[type(node.op)]
        return op(left, right)
    else:
        raise ValueError("Invalid expression")

while True:
    expression = input("Enter math expression or 'exit': ")

    if expression.lower() == "exit":
        break

    try:
        tree = ast.parse(expression, mode='eval')
        result = evaluate(tree.body)
        print(result)
    except ZeroDivisionError:
        print("Error: Division by zero")
    except:
        print("Error: Invalid expression")