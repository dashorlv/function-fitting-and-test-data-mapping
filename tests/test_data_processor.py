import unittest

import pandas as pd

from data_processor import DataProcessor


class TestDataProcessor(unittest.TestCase):
    data_processor = DataProcessor()
    y_train = pd.Series([1.0, 2.0, 3.0])
    y_ideal = pd.Series([1.5, 2.5, 3.5])

    def test_deviation(self):
        result = self.data_processor.deviation( self.y_train, self.y_ideal)
        expected = pd.Series([-0.5, -0.5, -0.5])
        pd.testing.assert_series_equal(result, expected)

    def test_deviation_squared(self):
        result = self.data_processor.deviation_squared( self.y_train, self.y_ideal)
        expected = pd.Series([0.25, 0.25, 0.25])
        pd.testing.assert_series_equal(result, expected)

    def test_sum_squared(self):
        result = self.data_processor.sum_squared( self.y_train, self.y_ideal)
        assert result == 0.75

    def test_abs_deviation(self):
        result = self.data_processor.abs_deviation( self.y_train, self.y_ideal)
        expected = pd.Series([0.5, 0.5, 0.5])
        pd.testing.assert_series_equal(result, expected)
        pass

if __name__ == "__main__":
    unittest.main()