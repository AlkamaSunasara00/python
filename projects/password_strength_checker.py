import string

password= input("enter a possword : ")

has_upper = any(ch.isupper() for ch in password)
has_lower = any(ch.islower() for ch in password)
has_digit = any(ch.isdigit() for ch in password)
has_special = any(ch in string.punctuation for ch in password)


if len(password) >= 8 and has_upper and has_lower and has_digit and has_special:
    print("your password is strong")
elif len(password) >=6 :
    print("password is medium")
else:
    print("your password is weak")