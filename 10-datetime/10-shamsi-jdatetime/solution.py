"""تبدیل میلادی به شمسی با jdatetime"""

from datetime import date

import jdatetime

sample = date(2025, 7, 10)
shamsi = jdatetime.date.fromgregorian(date=sample)
print(shamsi.strftime("%Y/%m/%d"))
