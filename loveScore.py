def calculate_love_score():
    name1 = "Angela Yu"
    name2 = "Jack Bauer"
    score1 = 0
    score2 = 0
    
    # Count letters in "TRUE" for name1
    for char in name1:
        if char.upper() in "TRUE":
            score1 += 1
            
    # Count letters in "LOVE" for name2
    for char in name2:
        if char.upper() in "LOVE":
            score2 += 1
            
    # Combine scores as two-digit number
    print(str(score1) + str(score2))

calculate_love_score()
