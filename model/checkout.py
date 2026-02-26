class Checkout:

    def __init__(self):
        self.__VAT = 0.075


    def total_cost_of_products(self, cart):
        products = cart.get_products()
        sum = 0
        for item in products:
            sum += item.get_item_price() * item.get_item_quantity()
        return sum
    #
    def calculate_vat(self, cart):
        total_cost = self.total_cost_of_products(cart)
        vat = total_cost * self.__VAT
        return vat

    def calculate_total(self, cart):
        vat = self.calculate_vat(cart)
        subtotal = self.total_cost_of_products(cart)
        return subtotal + vat



# https://github.com/odiliemmanuel/Checkout-python.git








































