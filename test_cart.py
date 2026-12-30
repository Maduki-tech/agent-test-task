import unittest

from cart import shipping, subtotal, total


class CartTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal([(10, 2), (5, 1)]), 25)

    def test_shipping_small_order(self):
        self.assertEqual(shipping(20), 4.90)

    def test_shipping_large_order(self):
        self.assertEqual(shipping(80), 0)

    def test_shipping_at_threshold(self):
        self.assertEqual(shipping(50), 0)

    def test_total(self):
        self.assertEqual(total([(10, 2)]), 24.90)


if __name__ == "__main__":
    unittest.main()
