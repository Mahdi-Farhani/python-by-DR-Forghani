"""نمایش مؤلفه‌های ساعت و تاریخ محلی"""

import time

t = time.localtime()
print(f"{t.tm_year:04d}-{t.tm_mon:02d}-{t.tm_mday:02d} "
      f"{t.tm_hour:02d}:{t.tm_min:02d}:{t.tm_sec:02d}")
