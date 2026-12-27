"""شمارش معکوس ۱۰ ثانیه‌ای"""

from time import sleep

for i in range(10, -1, -1):
    print(i, flush=True)
    if i > 0:
        sleep(1)
print("Done")
