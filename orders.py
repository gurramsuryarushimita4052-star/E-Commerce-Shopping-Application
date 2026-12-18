class Orders:

    def __init__(self, orderid, customerid, productname,
                 quantity, price, amount, date):

        self.orderid = orderid
        self.customerid = customerid
        self.productname = productname
        self.quantity = quantity
        self.price = price
        self.amount = amount
        self.date = date

    def __str__(self):
        return (
            f"Order ID: {self.orderid}\n"
            f"Customer ID: {self.customerid}\n"
            f"Product Name: {self.productname}\n"
            f"Quantity: {self.quantity}\n"
            f"Price: Rs.{self.price}\n"
            f"Amount: Rs.{self.amount}\n"
            f"Date: {self.date}"
        )