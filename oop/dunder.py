# dunder method => magic method
# __init__ => constructor

# operator overloading => same operator can have different meaning
# + , -, *, /, >, < 
# object use => dunder method => operator overloading

class Cordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Cordinate(self.x + other.x, self.y + other.y)
 
   

p1 = Cordinate(10, 40)
p2 = Cordinate(50, 40)

total = p1 + p2

print(total.x, total.y)


 



# + => __add__ ,
# > => __gt__ , 
# < => __lt__, 
# - => __sub__, 
# * => __mul__, 
# / =>   __truediv__
# == => __eq__
# != => __ne__





