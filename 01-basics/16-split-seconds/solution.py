"""تبدیل ثانیه به ساعت، دقیقه و ثانیه"""

total = int(input())
hours = total // 3600
remaining = total % 3600
minutes = remaining // 60
seconds = remaining % 60
print(hours, minutes, seconds)
