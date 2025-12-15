from abc import ABC, abstractmethod

class Coffee(ABC):
    @abstractmethod
    def cost(self):
        pass

class BasicCoffee(Coffee):
    def cost(self):
        return 100
    
class CoffeeDecorator(Coffee):
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost()
    
class MilkDecorator(CoffeeDecorator):
    def cost(self):
        return super().cost() + 20
    
class ChocolateDecorator(CoffeeDecorator):
    def cost(self):
        return super().cost() + 30
    
coffee = ChocolateDecorator(MilkDecorator(BasicCoffee()))

print(coffee.cost())
