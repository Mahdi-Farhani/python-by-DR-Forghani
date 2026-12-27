"""اختلاف روزهای دو تاریخ ثابت"""

from datetime import date

start = date(2025, 1, 1)
end = date(2025, 12, 31)
print((end - start).days)
