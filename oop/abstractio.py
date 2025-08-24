# abstraction => hide the implementation details and show only the functionality
# what is done but not how it is done
# abstract method => method without body
# abc => abstract base class => blueprint

from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def do_work(self, task):
        print("Employee is working on", task)

    def take_break(self):
        print("Employee is taking a break")

class Programmer(Employee):
    def do_work(self, task):
        print("Programmer is working on", task)

class Tester(Employee):
    def do_work(self, task):
        print("Tester is ", task)

Programmer = Programmer()
Programmer.do_work("Authentication")
Programmer.take_break()

Tester = Tester()
Tester.do_work("finding and reporting bug")
Tester.take_break()


# atm machine => all bank same features
# atm machine => blue print, check_balance, withdraw_blance
# bank => Nabil, NIMB, SBI