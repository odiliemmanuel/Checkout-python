class Invoice:

    def __init__(self, cart, subtotal, total_cost, vat):
        self.cart = cart
        self.vat = vat
        self.subtotal = subtotal
        self.total_cost = total_cost

    def display_all_products_with_prices(self, cart):
       print("=======INVOICE========\n")
       print("Products\t\tQuantity\t\tPrice\n")

       for item in self.cart.get_products():
           print(f"{item.get_item_name():>15} {item.get_item_quantity():.2f} {item.get_item_price():>15}")

       print(f"Subtotal: {self.subtotal:.2f}")
       print(f"VAT(7.5%) : \t {self.vat:.2f}")
       print(f"Total Cost :  \t{self.total_cost:< 15}")
       print("=======================\n")


    def get_total(self):
        return self.total_cost

    def get_vat(self):
        return self.vat