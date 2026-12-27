"""تشخیص عدد اول"""

n = int(input())
is_prime = n >= 2
if is_prime:
    for divisor in range(2, n):
        if n % divisor == 0:
            is_prime = False
            break
print("Yes" if is_prime else "No")
