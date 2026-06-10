import unittest
from Assignment5 import fahrenheitToCelsius, fibonacciNumber


class TestAssignment5(unittest.TestCase):

    def testFreezingPoint(self):
        self.assertAlmostEqual(fahrenheitToCelsius(32), 0)

    def testBoilingPoint(self):
        self.assertAlmostEqual(fahrenheitToCelsius(212), 100)

    def testNegativeTemperature(self):
        self.assertAlmostEqual(fahrenheitToCelsius(-40), -40)

    def testTemperatureTypeError(self):
        with self.assertRaises(TypeError):
            fahrenheitToCelsius("100")

    def testFibonacciZero(self):
        self.assertEqual(fibonacciNumber(0), 0)

    def testFibonacciOne(self):
        self.assertEqual(fibonacciNumber(1), 1)

    def testFibonacciFive(self):
        self.assertEqual(fibonacciNumber(5), 5)

    def testFibonacciTen(self):
        self.assertEqual(fibonacciNumber(10), 55)

    def testFibonacciNegative(self):
        with self.assertRaises(ValueError):
            fibonacciNumber(-1)

    def testFibonacciTypeError(self):
        with self.assertRaises(TypeError):
            fibonacciNumber(3.5)


if __name__ == "__main__":
    unittest.main()