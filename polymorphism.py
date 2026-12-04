'''
we can see the work method is used in the child classes as well as the parent class.
python looks to use the child class first. if there is not child chass, then it defaults to the parent class.

One can also use the ABC (Abstract base classes) module to force Abstraction.
Abstraction means that the child classes must have the Parent methods, which forces the parent blueprint to be followed.


'''

class Staff:
    
    def __init__(self, name, shift):
        self.name = name
        self.shift = shift
    
    def start_work(self):
        print(f"{self.name} is starting work on {self.shift} shift.")

    def work(self):
        print(f"{self.name} is working")

class Waiter(Staff):
    
    def take_order(self):
        print(f"{self.name} is taking an order")

    def work(self):
        self.take_order()

class Chef(Staff):
    
    def cook_food(self, dish="pizza"):
        print(f"{self.name} is cooking {dish}")

    def work(self):
        self.cook_food()

raj = Waiter("Raj", "morning")
amit = Chef("Amit", "evening")

raj.work()
amit.work()




