"""محاسبهٔ تخفیف پلکانی سفارش"""

amount = float(input())
if amount < 0:
    print("Invalid amount.")
else:
    if amount >= 2000:
        rate = 0.15
    elif amount >= 1000:
        rate = 0.10
    elif amount >= 500:
        rate = 0.05
    else:
        rate = 0
    print(f"{amount * (1 - rate):.2f}")
