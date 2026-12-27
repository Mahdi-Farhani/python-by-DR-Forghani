"""اندازه‌گیری مدت حضور از ورود تا خروج"""

from datetime import datetime

pattern = "%Y-%m-%d %H:%M"
try:
    entered = datetime.strptime(input(), pattern)
    exited = datetime.strptime(input(), pattern)
    if exited < entered:
        print("Exit cannot be before entry.")
    else:
        print(exited - entered)
except ValueError:
    print("Enter YYYY-MM-DD HH:MM.")
