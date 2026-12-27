"""اجزای زمان UTC و زمان محلی"""

import time

now = time.time()
pattern = "%Y-%m-%d %H:%M:%S"
print("UTC:", time.strftime(pattern, time.gmtime(now)))
print("Local:", time.strftime(pattern, time.localtime(now)))
