from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class GooglePay(Payment):

    def pay(self, amount):
        print("Payment using Google Pay:", amount)
        print("Payment Successful!")

class PhonePe(Payment):

    def pay(self, amount):
        print("Payment using PhonePe:", amount)
        print("Payment Successful!")

class CreditCard(Payment):

    def pay(self, amount):
        print("Payment using Credit Card:", amount)
        print("Payment Successful!")