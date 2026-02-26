class Invoice:

    def __init__(self, cart, subtotal, total_cost, vat):
        self.cart = cart
        self.vat = vat
        self.subtotal = subtotal
        self.total_cost = total_cost

    def display_all_products_with_prices(self, cart):
       print("=======INVOICE========\n")
       print("Products\t\tQuantity\t\tPrice\n")

       for item in cart.get_products():
           print(f"{item.get_item_name():>15} {item.get_item_quantity():>} {item.get_item_price():>15}")

       print(f"================================\n\t\t\t\t\t\tSubtotal: {self.subtotal}\n")
       print(f"\t\t\t\t\t\tTotal Cost: {self.vat:< 15}")
       print(f"\t\t\t\t\t\tTotal Cost: {self.total_cost:< 15}")

