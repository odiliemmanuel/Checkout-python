import re

from products import Product


class Cart:

    def __init__(self):
        self.__products = []
        self.__number_of_products = 0
        self.__id = 1


    def get_number_of_products(self):
        return self.__number_of_products


    def add_items(self, item_name, quantity, price):

        my_product = Product(item_name, quantity, price, self.__id)

        self.__products.append(my_product)

        self.__number_of_products += 1
        self.__id += 1


        self.validate_quantity()
        self.validate_product_name()
        self.validate_product_price()




    def validate_quantity(self):
        for product in self.__products:
            if product.get_item_quantity() < 1:
                raise ValueError("Quantity cannot be less than 1")


    def validate_product_name(self):
        for product in self.__products:
            if not re.fullmatch("^[A-Za-z]+$", product.get_item_name()):
                raise ValueError("Product name must contain only letters")


    def validate_product_price(self):
        for product in self.__products:
            if product.get_item_price() < 50:
                raise ValueError("Price cannot be less than 50")


    def remove_item_by_id(self, id):
        for product in self.__products:
            if product.get_item_id() == id:
                self.__products.remove(product)
                self.__number_of_products -=1
                return product

        self.validate_method_remove_id(id)
        return None


    def validate_method_remove_id(self, id):
        for product in self.__products:
            if product.get_item_id() != id:
                raise ValueError("Product Not Found")


    def get_products(self):
        return self.__products

