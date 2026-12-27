"""محیط و مساحت با math.pi"""

import math

r = float(input())
if r < 0:
    print("Invalid radius.")
else:
    print(f"{2 * math.pi * r:.6f}")
    print(f"{math.pi * r ** 2:.6f}")
