"""بازی حدس عدد با راهنمای بالاتر یا پایین‌تر"""

import random

secret = random.randint(1, 100)
attempts = 0
print("Guess an integer from 1 to 100:")
while True:
    try:
        guess = int(input())
    except EOFError:
        print("Game stopped.")
        break
    except ValueError:
        print("Enter an integer.")
        continue
    if not 1 <= guess <= 100:
        print("Out of range.")
        continue
    attempts += 1
    if guess < secret:
        print("Higher")
    elif guess > secret:
        print("Lower")
    else:
        print("Attempts:", attempts)
        break
