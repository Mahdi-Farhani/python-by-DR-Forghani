"""قرعه‌کشی شمارهٔ حساب فرضی در یک بازه"""

import random

first = int(input())
last = int(input())
if first > last:
    first, last = last, first
print("Winner:", random.randint(first, last))
