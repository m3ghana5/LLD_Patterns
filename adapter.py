class PaymentGateway:
    def pay(self, amount):
        pass

class RazorPayAPI:
    def make_payment(self, money):
        print(f"RazorPay payment: {money}")

class RazorPayAdapter(PaymentGateway):
    def __init__(self, razorpay: RazorPayAPI):
        self.razorpay = razorpay

    def pay(self, amount):
        self.razorpay.make_payment(amount)

gateway = RazorPayAdapter(RazorPayAPI())
gateway.pay(1000)