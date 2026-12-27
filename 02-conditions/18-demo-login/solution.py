"""مقایسهٔ نام کاربری و رمز عبور آزمایشی"""

username = input()
password = input()
if username == "student" and password == "python-demo":
    print("Login successful.")
else:
    print("Invalid credentials.")
