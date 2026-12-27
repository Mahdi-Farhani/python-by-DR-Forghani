"""رشتهٔ تمرینی با random و رمز با secrets"""

import random
import secrets
import string

size = int(input())
alphabet = string.ascii_letters + string.digits + string.punctuation
if not 16 <= size <= 256:
    print("Enter a length from 16 to 256.")
else:
    demo = "".join(random.choices(alphabet, k=size))
    password = "".join(secrets.choice(alphabet) for i in range(size))
    print("Demo:", demo)
    print("Password:", password)
