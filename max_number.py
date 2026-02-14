import random

number_of_scores = 30
all_scores = []

def random_scores():
    for _ in range(number_of_scores):
        value = random.randint(0, 100)
        all_scores.append(value)

random_scores()

# Find the highest value manually
highest = all_scores[0]  # start by assuming the first number is the largest
for score in all_scores:
    if score > highest:
        highest = score  # update highest if a bigger number is found

print("Scores:", all_scores)
print("Highest score:", highest)
