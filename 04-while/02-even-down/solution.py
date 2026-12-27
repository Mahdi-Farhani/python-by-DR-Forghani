"""نمایش نزولی عددهای زوج تا ۲"""

n = int(input())
if n % 2 != 0:
    n -= 1
while n >= 2:
    print(n)
    n -= 2
