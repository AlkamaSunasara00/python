# import requests

# def convert_currency(amount, from_curr, to_curr):
#     url = f"https://api.exchangerate-api.com/v4/latest/{from_curr.upper()}"
#     response = requests.get(url)
#     data = response.json()
    
#     if to_curr.upper() not in data["rates"]:
#         print("Invalid currency code")
#         return
#     rate = data["rates"][to_curr.upper()]
#     converted = amount * rate
#     print(f"{amount} {from_curr.upper()} = {converted:.2f} {to_curr.upper()}")

# amount = float(input("Enter amount: "))
# from_curr = input("From currency (e.g. USD): ")
# to_curr = input("To currency (e.g. INR): ")

# convert_currency(amount, from_curr, to_curr)
