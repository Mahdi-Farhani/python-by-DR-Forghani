"""شمارش ارقام صفر با while"""

n = abs(int(input()))
count = 0
if n == 0:
    count = 1
while n > 0:
    if n % 10 == 0:
        count += 1
    n //= 10
print(count)
