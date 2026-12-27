"""شمارهٔ روز هفته با دو قرارداد"""

from datetime import date

day = date(2025, 1, 1)
print(day.weekday())
print(day.isoweekday())
