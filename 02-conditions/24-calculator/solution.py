"""ماشین‌حساب و کنترل تقسیم بر صفر"""

a = float(input())
operator = input().strip()
b = float(input())
if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    if b == 0:
        print("Division by zero is undefined.")
    else:
        print(a / b)
else:
    print("Unknown operator.")
