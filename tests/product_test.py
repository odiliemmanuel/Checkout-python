import unittest

from cart import Cart


class ProductTest(unittest.TestCase):

    def setUp(self):
        self.cart = Cart()




    def test_that_list_of_products_is_empty(self):
        self.assertEqual(0, self.cart.get_number_of_products())


    def test_that_i_can_add_items_to_cart_and_size_increases(self):

        self.assertEqual(0, self.cart.get_number_of_products())

        self.cart.add_items("Laptop", 2, 150_000)
        self.cart.add_items("Bag", 4, 5_000)
        self.cart.add_items("shoe", 1, 10_000)

        self.assertEqual(3, self.cart.get_number_of_products())


    def test_that_if_items_price_is_less_than_50_and_quantity_is_less_than_1_error_is_thrown(self):
        self.assertEqual(0, self.cart.get_number_of_products())

        self.cart.add_items("Laptop", 1, 50)

        self.assertEqual(1, self.cart.get_number_of_products())



    def test_that_i_can_remove_a_product_from_cart(self):
        self.assertEqual(0, self.cart.get_number_of_products())

        self.cart.add_items("Laptop", 2, 150_000)
        self.cart.add_items("Bag", 4, 5_000)
        self.cart.add_items("shoe", 1, 10_000)

        self.assertEqual(3, self.cart.get_number_of_products())

        self.cart.remove_item_by_id(2)
        self.assertEqual(2, self.cart.get_number_of_products())




    def test_that_while_removing_item_from_cart_if_item_doesnt_exist_error_is_thrown(self):
        self.assertEqual(0, self.cart.get_number_of_products())

        self.cart.add_items("Laptop", 2, 150_000)
        self.cart.add_items("Bag", 4, 5_000)
        self.cart.add_items("shoe", 1, 10_000)

        self.assertEqual(3, self.cart.get_number_of_products())

        self.assertRaises(ValueError, self.cart.remove_item_by_id, 5)

        self.assertEqual(3, self.cart.get_number_of_products())







