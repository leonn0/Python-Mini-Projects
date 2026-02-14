import random

print(f"Welcome, I assume you have had a nice meal and now its time for one of you to pay up....")
print("Insert all the names here and I will pick randomly")

friends = list(map(str, input("Enter the names of everyone: ").split()))

print(f"Bad luck for...{random.choice(friends)} as he has to pay")

