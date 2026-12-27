"""تایمر نزولی تنظیم‌پذیر"""

import time

seconds = int(input())
if seconds < 0:
    print("Enter a non-negative duration.")
else:
    for left in range(seconds, -1, -1):
        minutes, second = divmod(left, 60)
        print(f"{minutes:02d}:{second:02d}", flush=True)
        if left > 0:
            time.sleep(1)
    print("Time's up!")
