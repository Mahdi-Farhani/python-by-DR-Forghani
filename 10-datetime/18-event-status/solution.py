"""تشخیص وضعیت رویداد از تاریخ دریافتی"""

from datetime import date

try:
    event = date.fromisoformat(input())
    reference_text = input().strip()
    today = date.fromisoformat(reference_text) if reference_text else date.today()
    if event < today:
        print("Past")
    elif event == today:
        print("Today")
    else:
        print("Future")
except ValueError:
    print("Enter dates in YYYY-MM-DD format.")
