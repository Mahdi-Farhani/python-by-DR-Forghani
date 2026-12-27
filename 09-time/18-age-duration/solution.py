"""پروژهٔ زمان سپری‌شده از لحظهٔ تولد"""

import time
from datetime import datetime, timezone

try:
    birth = datetime.strptime(input(), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
    elapsed = time.time() - birth.timestamp()
    if elapsed < 0:
        print("Birth timestamp is in the future.")
    else:
        seconds = int(elapsed)
        print("Seconds:", seconds)
        print("Minutes:", seconds // 60)
        print("Hours:", seconds // 3600)
except ValueError:
    print("Use YYYY-MM-DD HH:MM:SS in UTC.")
