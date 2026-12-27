"""بزرگ‌ترین رقم با while"""

n = abs(int(input()))
largest = 0
while n > 0:
    digit = n % 10
    if digit > largest:
        largest = digit
    n //= 10
print(largest)
