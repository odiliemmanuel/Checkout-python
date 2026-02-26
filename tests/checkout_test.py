import unittest

from cart import Cart
from checkout import Checkout
from products import Product


class CheckoutTest(unittest.TestCase):

    def setUp(self):
        self.checkout = Checkout()


    def test_that_method_return_total_cost_of_product(self):
        cart = Cart()
        cart.add_items("Laptop", 2, 150_000)
        self.assertEqual(300_000, self.checkout.total_cost_of_products(cart))

    def test_that_i_can_calculate_for_subtotal_of_products(self):
        cart = Cart()
        cart.add_items("Laptop", 2, 150_000)
        cart.add_items("Beans", 6, 200_000)
        self.assertEqual(1500_000, self.checkout.total_cost_of_products(cart))
        self.assertEqual(1125000, self.checkout.calculate_vat(cart))



    def test_that_i_can_calculate_final_total(self):
        cart = Cart()
        cart.add_items("Laptop", 2, 150_000)
        cart.add_items("Beans", 6, 200_000)
        self.assertEqual(1500_000, self.checkout.total_cost_of_products(cart))
        self.assertEqual(1125000, self.checkout.calculate_vat(cart))
        self.assertEqual(2625000, self.checkout.calculate_total(cart))
