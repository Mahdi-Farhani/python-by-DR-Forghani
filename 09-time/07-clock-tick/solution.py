"""ساعت دیجیتال با به‌روزرسانی ثانیه‌ای"""

import time

try:
    while True:
        print(time.strftime("%H:%M:%S"), end="\r", flush=True)
        time.sleep(1)
except KeyboardInterrupt:
    print("\nClock stopped.")
