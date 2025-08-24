# polymorphism => different child class can have same method 
class Animal:
    def info(self):
        print("Animal")

class Plant:
    def info(self):
        print("Plant")

class Human:
    def info(self):
        print("Human")

for obj in [Animal(), Plant(), Human()]:
    obj.info()