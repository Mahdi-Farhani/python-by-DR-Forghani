"""فاکتوریل با while"""

n = int(input())
if n < 0:
    print("Enter a non-negative integer.")
else:
    factorial = 1
    while n > 1:
        factorial *= n
        n -= 1
    print(factorial)
