"""کرنومتر با قالب ساعت، دقیقه، ثانیه و هزارم"""

import time

start = time.perf_counter()
try:
    while True:
        elapsed = time.perf_counter() - start
        milliseconds = int(elapsed * 1000)
        seconds, milliseconds = divmod(milliseconds, 1000)
        minutes, seconds = divmod(seconds, 60)
        hours, minutes = divmod(minutes, 60)
        print(f"{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:03d}", end="\r", flush=True)
        time.sleep(0.02)
except KeyboardInterrupt:
    print(f"\nElapsed: {time.perf_counter() - start:.3f} seconds")
