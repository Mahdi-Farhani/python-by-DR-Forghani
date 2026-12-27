"""پروژهٔ ساعت رسمی چند پایتخت"""

import time
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

capitals = {"Tehran": "Asia/Tehran", "London": "Europe/London", "Tokyo": "Asia/Tokyo"}
repeats = int(input())
if repeats < 1:
    print("Enter at least one update.")
else:
    for update in range(repeats):
        now = datetime.now(timezone.utc)
        for name, zone in capitals.items():
            local = now.astimezone(ZoneInfo(zone))
            print(f"{name} {local:%Y-%m-%d %H:%M:%S %z}", flush=True)
        if update + 1 < repeats:
            time.sleep(1)
