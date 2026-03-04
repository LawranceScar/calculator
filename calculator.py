import os



def inputHandling(userRequest):
    expectedOperations = ["+", "-", "*", "/", "^" ]
    currentOperation = None

    for operation in expectedOperations:
        if operation in userRequest:
            currentOperation = operation
            break
    parts = userRequest.split(currentOperation) if currentOperation else []
    return calculation(parts, currentOperation)


def calculation(parts, currentOperation):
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


def output():
    userRequest = input("\n")
    result = inputHandling(userRequest)
    print("Result:", result)

output()
input()
os.system("cls")

