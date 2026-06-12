import unittest

import pandas as pd
from function_test_mapping import FunctionTestMapper


class TestFunctionTestMapper(unittest.TestCase):
    df_test = pd.DataFrame({
        "x": [1.0, 2.0, 3.0, 4.0, 5.0],
        "y": [1.2, 3.4, 5.6, 7.8, 9.1]
    })
    df_ideal = pd.DataFrame({
        "x": [1.0, 2.0, 3.0, 4.0, 5.0],
        "y2": [1.2, 3, 5.6, 7, 9.1]
    })
    summary_df = pd.DataFrame({
        "ideal_function": ["y2"],
        "max_deviation": [0.8]
    })
    test_function_mapping = FunctionTestMapper(df_train=df_test, df_ideal=df_ideal, summary_df=summary_df)

    def test_best_function_fit(self):
        result = self.test_function_mapping.map_test_points()
        expected = pd.DataFrame({
            "x": [1.0, 2.0, 3.0, 4.0, 5.0],
            "y": [1.2, 3.4, 5.6, 7.8, 9.1],
            "Delta Y": [0.0, 0.4, 0.0, 0.8, 0.0],
            "No. of ideal func": ["y2", "y2", "y2", "y2", "y2"],
        })
        pd.testing.assert_frame_equal(result, expected)

if __name__ == "__main__":
    unittest.main()