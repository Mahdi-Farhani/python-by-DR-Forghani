"""مقایسهٔ ساعت محلی و UTC"""

import time

timestamp = time.time()
pattern = "%Y-%m-%d %H:%M:%S"
print("Local:", time.strftime(pattern, time.localtime(timestamp)))
print("UTC:", time.strftime(pattern, time.gmtime(timestamp)))
