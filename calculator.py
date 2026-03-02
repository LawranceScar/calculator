
firstNumber = input()
operation = input()
secondNumber = input()


actions = {
    "+": lambda x, y: x + y,
    "-": lambda x, y: x - y,
    "*": lambda x, y: x * y,
    "/": lambda x, y: x / y if y != 0 else "Error: You can't divide by zero"
}

result = actions[operation](float(firstNumber), float(secondNumber)) if operation in actions else "Error: Invalid operation"
print(result)   

