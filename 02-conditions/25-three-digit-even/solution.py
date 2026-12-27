"""تشخیص سه‌رقمی و زوج بودن هم‌زمان"""

n = int(input())
if 100 <= abs(n) <= 999 and n % 2 == 0:
    print("Yes")
else:
    print("No")
