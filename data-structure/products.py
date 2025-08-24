products = [
    {
        "id": 1,
        "name": "Dell XPS 13",
        "price": 1000,
        "category": ["Electronics", "Laptop"],
        "rating": 4.5,
        "quantity": 10
    },
      {
        "id": 2,
        "name": "Oppo",
        "price": 500,
        "category": ["Electronics", "Mobile"],
        "rating": 4.5,
        "quantity": 5

    },
      {
        "id": 3,
        "name": "RAM 8GB",
        "price": 230,
        "category": ["Electronics", "Accessories"],
        "rating": 4.5,
        "quantity": 5
    },
      {
        "id": 4,
        "name": "Headphone",
        "price": 1000,
        "category": ["Electronics", "Accessories"],
        "rating": 4.5,
         "quantity": 2
    },
     {
        "id": 5,
        "name": "Football",
        "price": 50,
        "category": ["Sports"],
        "rating": 4.5,
          "quantity": 5
    }
]


operation_key = '''
Operation key:
1. Add to wishlist
2. Remove from wishlist
3. Show wishlist
4. Show products
'''

wishlist = []


def showProducts():
    for product in products:
        print(f"Product ID: {product['id']}")
        print(f"Name: {product['name']}")
        print(f"Price: {product['price']}")
        print(f"Category: {product['category']}")
        print(f"Rating: {product['rating']}")
        print(f"Quantity: {product['quantity']}")
        print("\n")

def addToWishlist():
    showProducts()
    product_id = int(input("Enter product id: "))
    for product in products:
        if product['id'] == product_id:
            wishlist.append(product["name"])
            print("Product added to wishlist")
            break
   
def showWishlist():
    for product in wishlist:
        print(f"Name: {product}")
       


print(operation_key)
key = int(input("Enter your key: "))
if key == 1:
    addToWishlist()
elif key == 2:
    print("remove form wishlist")
elif key == 3:
    showWishlist()
elif key == 4:
   showProducts()
else:
    print("Invalid input")




