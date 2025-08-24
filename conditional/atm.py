# check pin
# 1. Check balance
# 2. withdraw
        # <=25000
        # multiple of 500 only

pin = 9797
balance = 30000
heading = '''
Welcome to NIMB Bank ATM
Putalisadak, Kathmandu
inof@xyz.com
'''
operation_key = '''
Operation key:
1. Check balance
2. Withdraw
'''
print(heading)
user_pin = int(input("Enter your pin: "))

if user_pin == pin:
   print("welcome user")
   print(operation_key)
   key = int(input("Enter your key: "))
   if key == 1:
       print(f"Your balance is {balance}")
   elif key ==2:
       withdraw = int(input("Enter withdraw amount: "))
       if withdraw <= 25000 and withdraw % 500 == 0:
           balance = balance - withdraw
           print("Withdraw successfull")
           print("Collect your cash")
           print(f"withdraw amount = {withdraw}")
           print(f"Your remmaining balance = {balance}")
           print("Thank you")
       else:
           print("Invalid withdraw amount")
   else:
        print("Invalid key")
else:
    print("Invalid pin")



