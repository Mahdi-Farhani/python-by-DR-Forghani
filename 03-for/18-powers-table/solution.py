"""جدول عدد، مربع و جذر ۱ تا ۱۰"""

import math

print("Number Square Root")
for i in range(1, 11):
    print(f"{i:6} {i ** 2:6} {math.sqrt(i):4.2f}")
