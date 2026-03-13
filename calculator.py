class Calculator:

    def calculate(expression: str):
        expectedOperations = ["+", "-", "*", "/", "^" ]
        currentOperation = None

        for operation in expectedOperations:
            if operation in expression:
                currentOperation = operation
                break
        parts = expression.split(currentOperation) if currentOperation else []

        actions = {
            "+": lambda x, y: x + y,
            "-": lambda x, y: x - y,
            "*": lambda x, y: x * y,
            "^": lambda x, y: x ** y,
            "/": lambda x, y: x / y if y != 0 else "Error: Can't divide by zero"
        }

        try:
            if currentOperation not in actions or len(parts) != 2:
                return "Error: Invalid operation"
            return actions[currentOperation](float(parts[0]), float(parts[1]))
        except ValueError:
            return "Error: Invalid input."
        
    
        
