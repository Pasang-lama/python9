class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def withdraw(self, amount):
        self.__balance -= amount
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount
        return self.__balance
    
ram = BankAccount(1700)
print(ram.get_balance())
print(ram.withdraw(500))
print(ram.deposit(1500))
