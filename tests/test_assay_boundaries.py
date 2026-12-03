
import math
import unittest


def assay_is_valid(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return False

    return math.isfinite(number) and 0 <= number <= 100


class TestAssayBoundaries(unittest.TestCase):

    def test_lower_boundary(self):
        self.assertTrue(assay_is_valid("0"))

    def test_upper_boundary(self):
        self.assertTrue(assay_is_valid("100"))

    def test_below_lower_boundary(self):
        self.assertFalse(assay_is_valid("-1"))

    def test_above_upper_boundary(self):
        self.assertFalse(assay_is_valid("101"))

    def test_non_numeric_value(self):
        self.assertFalse(assay_is_valid("invalid"))

    def test_missing_value(self):
        self.assertFalse(assay_is_valid(""))

    def test_non_finite_value(self):
        self.assertFalse(assay_is_valid("nan"))


if __name__ == "__main__":
    unittest.main()
