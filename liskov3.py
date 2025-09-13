class Payment:
    def pay(self, amount):
        pass

class CreditCardPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using credit card.")

class PayPalPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using PayPal.")

def process_payment(payment: Payment, amount):
    payment.pay(amount)

process_payment(CreditCardPayment(), 1000)
process_payment(PayPalPayment(), 500)
