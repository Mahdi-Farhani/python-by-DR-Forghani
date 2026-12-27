"""ریشه‌های حقیقی معادلهٔ درجه‌دو"""

import math

a = int(input())
b = int(input())
c = int(input())
if a == 0:
    print("Not a quadratic equation.")
else:
    delta = b ** 2 - 4 * a * c
    if delta > 0:
        root = math.sqrt(delta)
        print((-b + root) / (2 * a))
        print((-b - root) / (2 * a))
    elif delta == 0:
        print(-b / (2 * a))
    else:
        print("No real roots.")
