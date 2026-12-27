"""بزرگ‌ترین و کوچک‌ترین رقم با while"""

n = abs(int(input()))
largest = n % 10
smallest = n % 10
while n > 0:
    digit = n % 10
    if digit > largest:
        largest = digit
    if digit < smallest:
        smallest = digit
    n //= 10
print(largest, smallest)
