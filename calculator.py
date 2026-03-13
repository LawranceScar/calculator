class Calculator:

    def calculate(expression: str):
        expectedOperations = ["+", "-", "*", "/", "^" ]
        currentOperation = None
        numbers = ""

        for operation in expression :
            if operation in expectedOperations and len(numbers) != 0 and not currentOperation:
                currentOperation = operation
                numbers += " "
            else:
                numbers += operation    
            
        numbers = numbers.split()

        actions = {
            "+": lambda x, y: x + y,
            "-": lambda x, y: x - y,
            "*": lambda x, y: x * y,
            "^": lambda x, y: x ** y,
            "/": lambda x, y: x / y if y != 0 else "Error: Can't divide by zero"
        }

        try:
            if currentOperation not in actions or len(numbers) != 2:
                return "Error: Invalid operation"
            return actions[currentOperation](float(numbers[0]), float(numbers[1]))
        except ValueError:
            return "Error: Invalid input."
        
    
        
