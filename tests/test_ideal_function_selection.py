import unittest

import pandas as pd
from numpy.random import random

from data_processor import DataProcessor
from ideal_function_selection import IdealFunctionSelector


class TestIdealFunctionSelector(unittest.TestCase):
    df_train = pd.DataFrame({
        "x": [1.0, 2.0, 3.0, 4.0, 5.0],
        "y1": [1.2, 3.4, 5.6, 7.8, 9.1]
    })
    df_ideal = pd.DataFrame({
        "x": [1.0, 2.0, 3.0, 4.0, 5.0],
        "y1" : random(5),
        "y2" : [1,3,5,7,9]
        })
    ideal_function_selector = IdealFunctionSelector(df_train,df_ideal )


    def test_best_function_fit(self):
        result = self.ideal_function_selector.find_best_fit()
        expected = pd.DataFrame({
            "training_function": ["y1"],
            "ideal_function": ["y2"],
            "deviation": [1.21],
            "max_deviation": [0.8]
        })
        pd.testing.assert_frame_equal(result, expected)

if __name__ == "__main__":
    unittest.main()