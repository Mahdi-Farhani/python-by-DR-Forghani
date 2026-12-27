"""فاکتوریل با for"""

n = int(input())
if n < 0:
    print("Enter a non-negative integer.")
else:
    result = 1
    for i in range(1, n + 1):
        result *= i
    print(result)
