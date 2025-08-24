# oop => object oriented programming

# code reusability is very important

# class => template
# object => instance of class
# self => current object , (this)
# instance variable
# method => behaviour of object, function



class Person:
    def __init__(self, name, age):
        self.name = name 
        self.age = age
    def __str__(self):
        return f"{self.name} \n {self.age} "

p1 = Person("John", 20)
print(p1)
    



    


