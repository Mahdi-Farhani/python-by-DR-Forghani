"""قالب‌بندی و خواندن رشتهٔ زمان"""

import time

sample = "2026-12-05 12:14:51"
parsed = time.strptime(sample, "%Y-%m-%d %H:%M:%S")
print(time.strftime("%m/%d/%Y, %H:%M:%S", parsed))
print(time.strftime("%d/%m/%Y, %H:%M:%S", parsed))
