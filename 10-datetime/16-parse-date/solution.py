"""تبدیل رشتهٔ روز/ماه/سال با strptime"""

from datetime import datetime

try:
    day = datetime.strptime(input(), "%d/%m/%Y").date()
    print(day.isoformat())
except ValueError:
    print("Enter a valid DD/MM/YYYY date.")
