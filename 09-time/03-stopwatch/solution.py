"""کرنومتر ساده با توقف Ctrl+C"""

import time

start = time.perf_counter()
try:
    while True:
        elapsed = time.perf_counter() - start
        print(f"{elapsed:.2f} seconds", end="\r", flush=True)
        time.sleep(0.10)
except KeyboardInterrupt:
    print(f"\nElapsed: {time.perf_counter() - start:.3f} seconds")
