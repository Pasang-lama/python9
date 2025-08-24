# atm machine => all bank same features
# atm machine => blue print, check_balance, withdraw_blance
# bank => Nabil, NIMB, SBI
from abc import ABC, abstractmethod
class Atm(ABC):
    def __init__(self, balance, card_number, pin_number):
        self.balance = balance
        self.card_number = card_number
        self.pin_number = pin_number
        
    @abstractmethod
    def check_balance(self):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass
class Nabil(Atm):
    def __init__(self, balance, card_number, pin_number):
        super().__init__(balance, card_number, pin_number)
    def check_balance(self):
        return self.balance
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient balance"
        else:
            self.balance -= amount
            return self.balance

class NIMB(Atm):
    def __init__(self, balance, card_number, pin_number):
        super().__init__(balance, card_number, pin_number)
    def check_balance(self):
        return self.balance
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient balance"
        else:
            self.balance -= amount
            return self.balance

class SBI(Atm):
    def __init__(self, balance, card_number, pin_number):
        super().__init__(balance, card_number, pin_number)
    def check_balance(self):
        return self.balance
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient balance"
        else:
            self.balance -= amount
            return self.balance

user1 = Nabil(10000, 1234, 5678)
print(user1.check_balance())
print(user1.withdraw(70000))
