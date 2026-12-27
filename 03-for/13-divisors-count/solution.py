"""شمارش مقسوم‌علیه‌های مثبت"""

n = int(input())
if n <= 0:
    print("Enter a positive integer.")
else:
    count = 0
    for i in range(1, n + 1):
        if n % i == 0:
            count += 1
    print(count)
