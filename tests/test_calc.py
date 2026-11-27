import unittest
from calc import add, clamp, safe_divide


class TestCalc(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_clamp(self) -> None:
        self.assertEqual(clamp(5.0, 0.0, 10.0), 5.0)
        self.assertEqual(clamp(-2.0, 0.0, 10.0), 0.0)
        self.assertEqual(clamp(12.0, 0.0, 10.0), 10.0)
        with self.assertRaises(ValueError):
            clamp(1.0, 5.0, 2.0)


class TestSafeDivide(unittest.TestCase):
    def test_safe_divide(self) -> None:
        self.assertEqual(safe_divide(10.0, 2.0), 5.0)
        with self.assertRaises(ZeroDivisionError):
            safe_divide(1.0, 0.0)


if __name__ == "__main__":
    unittest.main()
