"""ساخت تاریخ دلخواه و مدیریت تاریخ نامعتبر"""

from datetime import date

try:
    year = int(input())
    month = int(input())
    day = int(input())
    print(date(year, month, day))
except ValueError:
    print("Invalid date.")
