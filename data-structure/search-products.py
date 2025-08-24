products = ["apple", "banana", "cherry", "grape", "kiwi", "lemon"]
# isFound = False
search = input("Enter a product name: ").lower()
# for product in products:
#     if search == product.lower():
#        isFound = True
#        break
#     else:
#        isFound = False

# if isFound:
#     print("Product found")
# else:
#     print("Product not found")




if search in products:
    print("Product found")
else:
    print("Product not found")


