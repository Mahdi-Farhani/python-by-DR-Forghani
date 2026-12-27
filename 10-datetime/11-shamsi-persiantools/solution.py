"""تبدیل میلادی به شمسی با persiantools"""

from datetime import date

from persiantools.jdatetime import JalaliDate

sample = date(2025, 7, 10)
print(JalaliDate.to_jalali(sample))
