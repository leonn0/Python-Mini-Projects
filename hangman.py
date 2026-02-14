import random

words = [
    "Moon", "Fire", "Tree", "Wolf", "Star", "Love", "Snow", "Rain", "Wind", "Rock",
    "Sand", "Fish", "Ship", "Game", "Cold", "Dark", "Blue", "Gold", "Bear", "King",
    "Door", "Ball", "Book", "Coin", "Bird", "Cat", "Dog", "Ice", "Leaf", "Seed",
    "Road", "Time", "Lake", "Iron", "Farm", "Nest", "Dust", "Flag", "Home", "Ring"
]

print("Welcome to Hangman! You have 6 guesses for a 4-letter word. Good luck!")

def get_word():
    # Pick a random 4-letter word
    return random.choice([w.lower() for w in words if len(w) == 4])

def hangman():
    secret = get_word()
    guesses_left = 6
    guessed_letters = []
    display = ["_"] * len(secret)

    while guesses_left > 0 and "_" in display:
        print("\nWord:", " ".join(display))
        print(f"Guesses left: {guesses_left}")
        user_letter = input("Pick a letter: ").lower()

        if not user_letter.isalpha() or len(user_letter) != 1:
            print("Please enter a single letter.")
            continue

        if user_letter in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(user_letter)

        if user_letter in secret:
            print("Nice one you guessed it right")
            for i, letter in enumerate(secret):
                if letter == user_letter:
                    display[i] = user_letter
                else:
                    guesses_left -= 1
                    print(f"Wrong, guess again, you have {guesses_left} guesses left")
    if "_" not in display:
        print(f"Congrats you won, the word was {secret}")
    else:
        print(f"Game over :(, the word was {secret}")

hangman()
        