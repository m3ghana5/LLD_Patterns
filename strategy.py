from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, amount): 
        pass

class NewUserDiscount(DiscountStrategy):
    def apply(self, amount): 
        return amount * 0.5
    
class SeasonalDiscount(DiscountStrategy):
    def apply(self, amount):
        return amount * 0.8
    
class NoDiscount(DiscountStrategy):
    def apply(self, amount):
        return amount
    
class Billing:
    def __init__(self, strategy: DiscountStrategy):
        self.strategy = strategy

    def checkout(self, amount):
        return self.strategy.apply(amount)
    

amount = 1000
bill = Billing(SeasonalDiscount())
print(bill.checkout(amount))