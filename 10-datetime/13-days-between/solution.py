"""تعداد روزهای بین دو تاریخ ورودی"""

from datetime import date

try:
    first = date.fromisoformat(input())
    second = date.fromisoformat(input())
    print(abs((second - first).days))
except ValueError:
    print("Enter dates in YYYY-MM-DD format.")
