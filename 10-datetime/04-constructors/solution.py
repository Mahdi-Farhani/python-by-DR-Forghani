"""ساخت تاریخ، ساعت، زمانِ کامل و مدت"""

from datetime import date, datetime, time, timedelta, timezone

print(date(2025, 5, 17))
print(time(14, 30))
print(datetime(2025, 5, 17, 14, 30, tzinfo=timezone.utc))
print(timedelta(days=3, hours=2))
