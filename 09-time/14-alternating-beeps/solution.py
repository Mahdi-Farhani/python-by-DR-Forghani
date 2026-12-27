"""تمرین دو بوق متناوب با time"""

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


for i in range(4):
    frequency = 1000 if i % 2 == 0 else 600
    print(f"Pulse {i + 1}", end="", flush=True)
    beep(frequency, 100)
    print()
    time.sleep(0.1)
