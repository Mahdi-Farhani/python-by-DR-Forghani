"""تشخیص زوج بودن رقم یکان"""

n = int(input())
if n < 0:
    n = -n
ones = n % 10
if ones % 2 == 0:
    print("Yes")
else:
    print("No")
