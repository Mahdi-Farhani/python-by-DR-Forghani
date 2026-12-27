"""محاسبهٔ موعد ۱۴ روز پس از ثبت"""

from datetime import datetime, timedelta

pattern = "%Y-%m-%d %H:%M"
try:
    created = datetime.strptime(input(), pattern)
    deadline = created + timedelta(days=14)
    print(deadline.strftime(pattern))
except ValueError:
    print("Enter YYYY-MM-DD HH:MM.")
