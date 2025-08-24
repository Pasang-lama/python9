class Animal:
    def __init__(self, name="Dog", types="Domestic"):
        self.name = name
        self.types = types
    def info(self):
        print(f"{self.name} is a {self.types} animal")

class wild(Animal):
    def info(self):
        super().info()
        print(f"Name: {self.name} \n Types: {self.types}")


d = Animal()
d.info()

w = wild("Tiger", "Wild")
w.info()

