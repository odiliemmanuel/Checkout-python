class Product:

    def __init__(self, name, quantity, price, id):
        self.__name = name
        self.__quantity = quantity
        self.__price = price
        self.__id = id



    def get_item_name(self):
        return self.__name

    def set_item_name(self, name):
        self.__name = name


    def get_item_id(self):
        return self.__id


    def get_item_quantity(self):
        return self.__quantity

    def set_item_quantity(self, quantity):
        self.__quantity = quantity



    def get_item_price(self):
        return self.__price

    def set_item_price(self, price):
        self.__price = price
