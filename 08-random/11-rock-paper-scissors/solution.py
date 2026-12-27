"""پروژهٔ سنگ، کاغذ، قیچی"""

import random

moves = ["rock", "paper", "scissors"]
beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
player = input().strip().lower()
if player not in moves:
    print("Choose rock, paper or scissors.")
else:
    computer = random.choice(moves)
    print("Computer:", computer)
    if player == computer:
        print("Draw")
    elif beats[player] == computer:
        print("You win")
    else:
        print("You lose")
