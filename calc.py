def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2

def mul(n1, n2):
    return n1 * n2

def div(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": div
}

def calculator():

    should_accumulate = True
    n1 = float(input("What will your first number be? "))

    while should_accumulate:
        
        for symbol in operations:
            print(symbol)

        operation_used = input("Pick an operation you would like to use: ")
        n2 = float(input("What will the second number be? "))

        calculation = operations[operation_used]
        answer = calculation(n1, n2)

        print(f"{n1} {operation_used} {n2} = {answer}")

        start_again = input(f"Type 'y' if you would like to continue calculating with {answer} or type 'n' if you would like to stop here: ")

        if start_again == "y":
            n1 = answer
        else:
            should_accumulate = False
            print("\n * 20")
            calculator()

calculator()
