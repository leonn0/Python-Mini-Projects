def clear_screen():
    print("\n" * 10000)

def calc_highest():
    highest_bid = max(names_and_bids, key=names_and_bids.get)
    print(highest_bid, names_and_bids[highest_bid])

names_and_bids = {}

more = "yes"

print("Welcome to the silent auction")

while more == "yes":
    name = input("What is your name? ")
    bid = int(input("How much do you want to bid? "))

    names_and_bids[name] = bid

    more = input("Is there going to be more bidders? (yes/no): ")

    if more == "yes":
        clear_screen()

calc_highest()
