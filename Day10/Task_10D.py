def add (n1, n2):
    return n1 + n2

def subtract (n1, n2):
    return n1 - n2

def multiply (n1, n2):
    return n1 * n2

def divide (n1, n2):
    return n1 / n2

operations = {
    "+": add, # assign function without parenthesis as a value to a variable
    "-": subtract,
    "*": multiply,
    "/": divide
}

# print(operations["*"](4,8))

def calculator():
    should_accumulate = True
    num1 = float(input("Please enter your first number: "))

    while should_accumulate:
        for symbol in operations:
            print(symbol)
        operation_symbol = input("Please enter your operation symbol: ")
        num2 = float(input("Please enter next number: "))
        answer = operations[operation_symbol](num1, num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")

        choice = input(f"Type 'y' to continue calculation with {answer} or type 'n' to start new calculation").lower()
        if choice == "y":
            num1 = answer
        else:
            should_accumulate = False
            print("\n" * 20)
            calculator()

calculator()