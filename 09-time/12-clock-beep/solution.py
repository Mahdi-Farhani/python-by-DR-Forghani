"""نمایش ساعت با بوق ثانیه‌شمار"""

import time

try:
    import winsound
except ImportError:
    winsound = None


def beep(frequency, milliseconds):
    if winsound is not None:
        winsound.Beep(frequency, milliseconds)
    else:
        print("\a", end="", flush=True)
        time.sleep(milliseconds / 1000)


try:
    while True:
        print(time.strftime("%H:%M:%S"), flush=True)
        beep(1000, 100)
        time.sleep(0.9)
except KeyboardInterrupt:
    print("Clock stopped.")
