"""نمونهٔ محاسبهٔ سن کامل با تاریخ مرجع ثابت"""

from datetime import date

birth = date(2000, 8, 20)
reference = date(2025, 6, 10)
age = reference.year - birth.year
if (reference.month, reference.day) < (birth.month, birth.day):
    age -= 1
print(age)
