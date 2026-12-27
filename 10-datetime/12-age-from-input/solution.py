"""دریافت تاریخ تولد و محاسبهٔ سن کامل"""

from datetime import date

try:
    birth = date.fromisoformat(input())
    reference_text = input().strip()
    reference = date.fromisoformat(reference_text) if reference_text else date.today()
    if birth > reference:
        print("Birth date is in the future.")
    else:
        age = reference.year - birth.year
        if (reference.month, reference.day) < (birth.month, birth.day):
            age -= 1
        print(age)
except ValueError:
    print("Enter dates in YYYY-MM-DD format.")
