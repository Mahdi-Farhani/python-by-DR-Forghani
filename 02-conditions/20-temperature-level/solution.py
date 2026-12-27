"""رده‌بندی دما در چهار سطح"""

temperature = float(input())
if temperature >= 35:
    print("Hot")
elif temperature >= 25:
    print("Warm")
elif temperature >= 15:
    print("Mild")
else:
    print("Cold")
