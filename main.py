from customer import Customer
from product import Product
from payments import CreditCard, GooglePay, PhonePe
from orders import Orders
from datetime import datetime
import random

print("===== WELCOME TO E-COMMERCE APPLICATION =====")

# Customer Registration

name = input("Enter your name: ")
phno = input("Enter your phone number: ")
email = input("Enter your email: ")
city = input("Enter your city: ")

id = random.randint(2000, 5000)

customer1 = Customer(id, name, phno, city, email)

print("\nCustomer Registration Successful!")
print(customer1)

# Main Menu

while True:

    option2 = input(
        "\n1. Shop\n"
        "2. Cart\n"
        "3. Make Payment\n"
        "4. Order Details\n"
        "5. Exit\n"
        "Enter your choice: "
    )

    # SHOP

    if option2 == "1":

        print("\n----- AVAILABLE PRODUCTS -----")

        p1 = Product(101, "AC", 55000, "LG")
        p2 = Product(102, "AC", 65000, "Crompton")
        p3 = Product(103, "Laptop", 60000, "HP")
        p4 = Product(104, "Laptop", 67000, "Dell")

        product_list = [p1, p2, p3, p4]

        for p in product_list:
            print(p)

        try:
            pid = int(input("Enter product ID: "))

            for p in product_list:
                if p.id == pid:
                    customer1.addProduct(p)
                    break
            else:
                print("Product not found!")

        except ValueError:
            print("Please enter a valid product ID!")

    # CART

    elif option2 == "2":

        print("\n----- YOUR CART -----")

        customer1.getCart()

        choice = input(
            "Do you want to remove a product? yes/no: "
        )

        if choice.lower() == "yes":

            try:
                pid = int(input("Enter product ID to remove: "))

                for p in customer1.cart:
                    if p.id == pid:
                        customer1.removeProduct(p)
                        break
                else:
                    print("Product not found!")

            except ValueError:
                print("Please enter a valid product ID!")

    # PAYMENT

    elif option2 == "3":

        if len(customer1.cart) == 0:
            print("Your cart is empty!")

        else:

            amount = sum(p.price for p in customer1.cart)

            print("Total Amount:", amount)

            print("\nSelect Payment Method:")
            print("1. Google Pay")
            print("2. PhonePe")
            print("3. Credit Card")

            payment_choice = input("Enter payment choice: ")

            if payment_choice == "1":
                payment1 = GooglePay()

            elif payment_choice == "2":
                payment1 = PhonePe()

            elif payment_choice == "3":
                payment1 = CreditCard()

            else:
                print("Invalid payment option!")
                continue

            payment1.pay(amount)

    # ORDER DETAILS

    elif option2 == "4":

        if len(customer1.cart) == 0:
            print("No orders available!")

        else:

            amount = sum(p.price for p in customer1.cart)

            orderid = random.randint(1000, 9999)

            productname = ", ".join(
                p.productname for p in customer1.cart
            )

            order1 = Orders(
                orderid,
                customer1.id,
                productname,
                len(customer1.cart),
                amount,
                amount,
                datetime.now().strftime("%d-%m-%Y")
            )

            print("\n----- ORDER DETAILS -----")
            print(order1)

    # EXIT

    elif option2 == "5":

        print("Thank you for using E-Commerce Application!")
        break

    else:
        print("Invalid option! Please try again.")