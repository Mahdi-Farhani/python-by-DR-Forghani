"""زوج‌های بین دو عدد با احتساب دو سر بازه"""

a = int(input())
b = int(input())
if a > b:
    a, b = b, a
for n in range(a, b + 1):
    if n % 2 == 0:
        print(n)
