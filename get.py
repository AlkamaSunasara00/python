# profile = {
#     'name':'alkama','age':22, "roll_no":24001102014
# }

# print(profile.get('roll_no','Not Found'))


# try:
#     num = int(input("enter number to devide : "))
#     result=10/num
#     print(f"resilt is {result}")
# except:
#     print("you cannnot devided by zero")





def cheack_password(password):
    if len(password) <8:
        raise Exception("your password is not strong")
    print(f"this is your password {password}")

try:
    password= (input("enter you password : "))
    cheack_password(password)
except Exception as e:
    print(e)


