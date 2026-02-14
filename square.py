def square(num):
    squared = num * num
    return squared


def is_even(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Numbner is not even")

def greet():
    name = input("What is your name? ")
    age = input("How old are you? ")

    print(f"Your name is {name} and you are {age} years old!! ")

greet()