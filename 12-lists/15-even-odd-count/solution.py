"""شمارش اعداد زوج و فرد در فهرست ۲۰ عددی"""

try:
    numbers = list(map(int, input().split()))
    if len(numbers) != 20:
        raise ValueError
except ValueError:
    print("Enter exactly 20 integers.")
else:
    even = sum(number % 2 == 0 for number in numbers)
    print(f"Even: {even}")
    print(f"Odd: {len(numbers) - even}")
