"""نمایش مقسوم‌علیه‌ها با while"""

n = int(input())
if n <= 0:
    print("Enter a positive integer.")
else:
    divisor = 1
    while divisor <= n:
        if n % divisor == 0:
            print(divisor)
        divisor += 1
