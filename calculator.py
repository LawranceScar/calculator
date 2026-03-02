
userRequest = input()
expectedOperations = ["+", "-", "*", "/", "^" ]
currentOperation = None

for operation in expectedOperations:
    if operation in userRequest:
        currentOperation = operation
        break

parts = userRequest.split(currentOperation) if currentOperation else []

actions = {
    "+": lambda x, y: x + y,
    "-": lambda x, y: x - y,
    "*": lambda x, y: x * y,
    "^": lambda x, y: x ** y,
    "/": lambda x, y: x / y if y != 0 else "Error: Can't divide by zero"
}

result = actions[currentOperation](float(parts[0]), float(parts[1])) if currentOperation and len(parts) == 2 else "Error: Invalid operation"
print(result)   
  
    