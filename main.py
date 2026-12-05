import random

choices = ["ROCK","PAPER","SCISSOR"]

your_score = 0
computer_score = 0
rounds = 0

print("----->START ROCK PAPER SCISSOR GAME<-----")

while your_score != 5 and computer_score != 5:
    print("-"*70)
    print("ROUND : ",rounds+1)

    player = input("CHOOSE : ROCK | PAPER | SCISSOR : ").strip().upper()
    if player not in choices:
        print("INVALID INPUT")
        continue

    computer = random.choice(choices)    

    print("YOU CHOOSE:",player)
    print("COMPUTER CHOOSE:",computer)
    
    rounds+=1
    
    if player == computer:
        print("TIE")
        print(f"YOUR SCORE : {your_score} | COMPUTER SCORE : {computer_score}")

    elif player == "ROCK" and computer == "SCISSOR":
        print("YOU WIN THE MATCH")
        your_score += 1
        print(f"YOUR SCORE : {your_score} | COMPUTER SCORE : {computer_score}")

    elif player == "PAPER" and computer == "ROCK" :
        print("YOU WIN THE MATCH")
        your_score += 1
        print(f"YOUR SCORE : {your_score} | COMPUTER SCORE : {computer_score}")    

    elif player == "SCISSOR" and computer == "PAPER"    :
        print("YOU WIN THE MATCH")
        your_score += 1
        print(f"YOUR SCORE : {your_score} | COMPUTER SCORE : {computer_score}")

    else:
        print("COMPUTER WIN THE MATCH")
        computer_score += 1
        print(f"YOUR SCORE : {your_score} | COMPUTER SCORE : {computer_score}")

if your_score == 5:
    print("YOU WON THE GAME")
    print(f"YOUR SCORE : {your_score} | COMPUTER SCORE : {computer_score}")

else:
    print("COMPUTER WON THE GAME")
    print(f"YOUR SCORE : {your_score} | COMPUTER SCORE : {computer_score}")