"""آخرین روز ماه با calendar.monthrange"""

import calendar
from datetime import date

try:
    year = int(input())
    month = int(input())
    date(year, month, 1)  # اعتبارسنجی سال و ماه
    _, days = calendar.monthrange(year, month)
    print(days)
except ValueError:
    print("Invalid year or month.")
