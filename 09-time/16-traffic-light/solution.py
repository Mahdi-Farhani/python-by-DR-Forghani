"""پروژهٔ شبیه‌ساز چراغ راهنمایی با تایمر"""

import time

red = int(input())
green = int(input())
yellow = int(input())
if min(red, green, yellow) < 0:
    print("Durations must be non-negative.")
else:
    for color, duration in [("RED", red), ("GREEN", green), ("YELLOW", yellow)]:
        for remaining in range(duration, -1, -1):
            print(color, remaining, flush=True)
            if remaining > 0:
                time.sleep(1)
