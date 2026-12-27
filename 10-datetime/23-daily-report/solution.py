"""گزارش روزانه با تاریخ ISO و ساعت UTC"""

from datetime import datetime, timezone

now = datetime.now(timezone.utc)
print("Report date:", now.date().isoformat())
print("Created at:", now.isoformat(timespec="seconds"))
