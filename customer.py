class Customer:

    def __init__(self, id, name, phoneno, city, email):
        self.id = id
        self.name = name
        self.phoneno = phoneno
        self.city = city
        self.email = email
        self.cart = []

    def __str__(self):
        return (
            f"Customer Details:\n"
            f"Customer ID: {self.id}\n"
            f"Name: {self.name}\n"
            f"Phone Number: {self.phoneno}\n"
            f"City: {self.city}\n"
            f"Email: {self.email}"
        )

    def addProduct(self, product):
        self.cart.append(product)
        print("Product added to cart successfully")

    def removeProduct(self, product):
        if product in self.cart:
            self.cart.remove(product)
            print("Product removed successfully")
        else:
            print("Product not found in cart")

    def getCart(self):
        if not self.cart:
            print("Cart is empty")
        else:
            print("Customer Cart:")
            for product in self.cart:
                print(product)