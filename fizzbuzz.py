numbers = []
newNumbers = []

for i in range(1, 100):
    numbers.append(i)
print(numbers)

def fizzBuzz():
    for j in numbers:
        if j % 3 == 0 and j % 5 == 0:
            newNumbers.append("FizzBuzz")
        elif j % 3 == 0:
            newNumbers.append("Fizz")
        elif j % 5 == 0:
            newNumbers.append("Buzz")
        else:
            newNumbers.append(j)

fizzBuzz()

print(newNumbers)
        
        
        