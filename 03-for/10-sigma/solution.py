"""مجموع اعداد ۱ تا n"""

n = int(input())
if n < 0:
    print("Enter a non-negative integer.")
else:
    total = 0
    for i in range(1, n + 1):
        total += i
    print(total)
