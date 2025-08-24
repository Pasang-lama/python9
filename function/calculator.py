def add(x, y):
    sum = x + y
    print(f"total sum is {sum}")

def sub(x, y):
    sub = x - y
    print(f"total sub is {sub}")

def mul(x, y):
    mul = x * y
    print(f"total mul is {mul}")

def div(x, y):
    div = x / y
    print(f"total div is {div}")


menu = '''
Operation key:
1. Add
2. Sub
3. Mul
4. Div
'''
print(menu)
key = int(input("Enter your key: "))
num1 = int(input("Enter a first  number: "))
num2 = int(input("Enter a Second  number: "))

if key == 1:
    add(num1, num2)
elif key == 2:
    sub(num1, num2)
elif key == 3:
    mul(num1, num2)
elif key == 4:
    div(num1, num2)
else:
    print("Invalid key")