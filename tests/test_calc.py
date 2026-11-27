import unittest
from calc import add, clamp


class TestCalc(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_clamp(self) -> None:
        self.assertEqual(clamp(5.0, 0.0, 10.0), 5.0)
        self.assertEqual(clamp(-2.0, 0.0, 10.0), 0.0)
        self.assertEqual(clamp(12.0, 0.0, 10.0), 10.0)
        with self.assertRaises(ValueError):
            clamp(1.0, 5.0, 2.0)


if __name__ == "__main__":
    unittest.main()
