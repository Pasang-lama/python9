# function => resuable block of code
# function is a block of code that performs a specific task
# to run function must be call
# two types of function => inbuild function and user define function

# print("hello world")
# print("Good Morining")
# input("Enter your name: ")
# type()


print("hello world")
def  sumTwoNumber(num1, num2):
    sum = num1 + num2
    print(f"total sum is {sum}")

x = int(input("Enter a first  number: "))
y = int(input("Enter a Second  number: "))
sumTwoNumber(x, y)


# camelcase => function name =>sumTwoNumber()
# snakecase => variable name => x, y, z => user_name, user_age
# pasalcase => class name => Student => StudentName



