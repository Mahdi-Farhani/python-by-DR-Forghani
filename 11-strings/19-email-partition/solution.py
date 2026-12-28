"""جدا کردن نام کاربری و دامنهٔ ایمیل با partition"""

email = input().strip()
username, separator, domain = email.partition("@")
if not separator or not username or not domain or "@" in domain or any(c.isspace() for c in email):
    print("Invalid email format.")
else:
    print(f"Username: {username}")
    print(f"Domain: {domain}")
