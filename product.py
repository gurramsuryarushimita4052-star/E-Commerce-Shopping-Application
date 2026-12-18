class Product:

    def __init__(self, id, productname, price, brand):
        self.id = id
        self.productname = productname
        self.price = price
        self.brand = brand

    def getproductdetails(self):
        return (
            f"Product ID: {self.id}, "
            f"Name: {self.productname}, "
            f"Price: Rs.{self.price}, "
            f"Brand: {self.brand}"
        )

    def __str__(self):
        return self.getproductdetails()