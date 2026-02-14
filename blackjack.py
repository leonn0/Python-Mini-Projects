import random

cards = [1,2,3,4,5,6,7,8,9,10,10,10,10]

def deal_card():
    return random.choice(cards)

def calculate_score(hand):
    return sum(hand)

playing = True

while playing:
    player = [deal_card(), deal_card()]
    dealer = [deal_card()]

    game_over = False

    while not game_over:
        player_score = calculate_score(player)
        dealer_score = calculate_score(dealer)

        print(f"Your cards: {player} and your score: {player_score} ")
        print(f"Dealer's first card: {dealer[0]}")

        if player_score > 21:
            print(f"You busted out with {player_score} ")
            game_over = True
            break

        choice = input("Type 'h' if you want to hit and 's' if you want to stand... ")

        if choice == 'h':
            player.append(deal_card())
        else:
            game_over = True
        
        while dealer_score < 17:
            dealer.append(deal_card())
            dealer_score = calculate_score(dealer)

        print(f"\nYour final hand: {player}, score: {player_score}")
        print(f"Dealer's final hand: {dealer}, score: {dealer_score}")

        if dealer_score > 21:
            print(f"Congrats you won, dealer busted with {dealer_score}")
        elif player_score > dealer_score:
            print(f"You won, your score: {player_score} was bigger than dealers score: {dealer_score}")
        elif player_score < dealer_score:
            print(f"Dealer wins with {dealer_score}, you had {player_score}")
        else:
            print("Its a draw")

        again = input("\n Play Again? (y or n)")
        if again == "n":
            playing = False
        else:
            print("\n" * 20)





