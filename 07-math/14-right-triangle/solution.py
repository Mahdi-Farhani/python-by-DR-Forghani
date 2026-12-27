"""بررسی قائم‌الزاویه بودن با hypot و isclose"""

import math

a = float(input())
b = float(input())
c = float(input())
a, b, c = sorted([a, b, c])
if a > 0 and a + b > c and math.isclose(math.hypot(a, b), c):
    print("Yes")
else:
    print("No")
