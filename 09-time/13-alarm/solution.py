"""تنظیم آلارم برای ساعت و دقیقهٔ دلخواه"""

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


hour = int(input())
minute = int(input())
if not (0 <= hour <= 23 and 0 <= minute <= 59):
    print("Invalid time.")
else:
    print(f"Waiting for {hour:02d}:{minute:02d}", flush=True)
    try:
        while True:
            now = time.localtime()
            if (now.tm_hour, now.tm_min) == (hour, minute):
                print("Wake up!", flush=True)
                for i in range(3):
                    beep(1000, 150)
                    time.sleep(0.15)
                break
            time.sleep(0.25)
    except KeyboardInterrupt:
        print("Alarm cancelled.")
