import random
print("Welcome to the number guessing game\nI will think of a random number between 1 and 100 and you have 10 guesses to get it right")

guesses = 10



def guess_the_number():
    number = random.randint(1, 100)

    difficulty = input("Choose your difficulty, Easy (10 guesses) or Hard (5 guesses)")

    if difficulty == "Easy":
        guesses = 10
    else:
        guesses = 5

    
    while guesses > 0:
        guess = int(input(f"You have {guesses} guesses left. Enter your guess: "))
        
        if guess == number:
            print(f"Congrats you have won and guessed right! The number was {number} and you got it in {10 - guesses + 1} guesses")
            break
        elif guess > number:
            print("Too high, go lower")
            guesses -= 1
        elif guess < number:
            print("Guess is too low, go higher")
            guesses -= 1
    
    if guesses == 0:
        print(f"You ran out of guesses! The number was {number}")

guess_the_number()