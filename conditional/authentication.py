heading = '''Welcome to XYZ Canteen
putalisadak, kathmandu
inof@xyz.com
'''
print(heading)
menu = '''
1. Tea : Rs. 30
2. Coffee : Rs. 50
3. Sandwich : Rs. 100
4. Juice : Rs. 80
'''
username = input("Enter username: ")
password = input("Enter password: ")

if username == "student" and password == "student123":
    print("Welcome student")
    print(f"Get 20% off on each food items")
    print(menu)
    order = input("Enter your order: ")
    quantity = int(input("Enter quantity: "))
    if order == "1":
        print("Tea: 30")
    elif order == "2":
        print("Coffee: 50")
    elif order == "3":
        print("Sandwich: 100")
    elif order == "4":
        print("Juice: 80")
    else:
        print("Invalid order")
elif username == "teacher" and password == "teacher123":
    print("Welcome teacher")
    print(f"Get 15% off on each food items")
    print(menu)
elif username == "admin" and password == "admin123":
    print("Welcome admin")
    print(f"Get 10% off on each food items")
    print(menu)
else:
    print("Invalid username or password")


