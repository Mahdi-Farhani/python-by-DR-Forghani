"""مساحت چندضلعی منتظم"""

import math

sides = int(input())
length = float(input())
if sides < 3 or length <= 0:
    print("Invalid polygon.")
else:
    area = sides * length ** 2 / (4 * math.tan(math.pi / sides))
    print(f"{area:.2f}")
