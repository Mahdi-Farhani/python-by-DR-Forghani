"""استفاده از نام مستعار dt برای ماژول"""

import datetime as dt

now = dt.datetime.now()
print(now.date())
print(now.strftime("%Y-%m-%d %H:%M:%S"))
