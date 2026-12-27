"""تبدیل زمان جاری UTC به Asia/Tehran"""

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

utc = datetime.now(timezone.utc)
tehran = utc.astimezone(ZoneInfo("Asia/Tehran"))
print("UTC:", utc.isoformat(timespec="seconds"))
print("Tehran:", tehran.isoformat(timespec="seconds"))
