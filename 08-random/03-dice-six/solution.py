"""تاس همراه پیام عدد ۶"""

import random

face = random.randint(1, 6)
print(face)
if face == 6:
    print("Congratulations!")
else:
    print("Try again.")
