from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass

class CreditCardProcessor(PaymentProcessor):
    def pay(self, amount: float) -> None:
        print(f"Paying {amount} using credit card")

class PayPalProcessor(PaymentProcessor):
    def pay(self, amount: float) -> None:
        print(f"Paying {amount} using PayPal")

class UPIProcessor(PaymentProcessor):
    def pay(self, amount: float) -> None:
        print(f"Paying {amount} using UPI")


class PaymentProcessorFactory:
    @staticmethod
    def createPayment(type):
        if type == "CreditCard":
            return CreditCardProcessor()
        elif type == "PayPal":
            return PayPalProcessor()
        elif type == "UPI":
            return UPIProcessor()
        else:
            return ValueError("invalid payment type")
        
payment_factory = PaymentProcessorFactory()

creditcard_processor = payment_factory.createPayment("CreditCard")
creditcard_processor.pay(24)