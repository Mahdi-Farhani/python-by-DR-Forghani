"""آزمون بخش‌پذیری عدد اول بر عدد دوم"""

a = int(input())
b = int(input())
if b == 0:
    print("Division by zero is undefined.")
elif a % b == 0:
    print("Yes")
else:
    print("No")
