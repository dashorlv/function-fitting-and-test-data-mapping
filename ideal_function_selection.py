"""Module for selecting the best-fit ideal functions using least-squares criterion."""

import pandas as pd

from data_processor import DataProcessor
from function_processor import FunctionProcessor


class IdealFunctionSelector(FunctionProcessor):
    """Selects the best ideal function for each training function by minimising sum of squared deviations."""

    def __init__(self, df_train, df_ideal):
        """Initialize the IdealFunctionSelector.

        Args:
            df_train: DataFrame with training data (x + y columns).
            df_ideal: DataFrame with ideal functions (x + y1...y50 columns).
        """
        super().__init__(df_ideal)
        self.df_train = df_train
        # self.df_ideal = df_ideal
        # self.data_processor = DataProcessor()

    def find_best_fit(self):
        """Find the best fit ideal function for each training function.
        Returns:
            A DataFrame with columns "training_function", "ideal_function", "deviation"."max_deviation".
        """
        y_cols_training = self.df_train.loc[:, self.df_train.columns != "x"]
        # y_cols_ideal = self.df_ideal.loc[:, self.df_ideal.columns != "x"]

        results = {}
        max_dev_results = {}
        for y_train in y_cols_training:
            results[y_train] = {}
            max_dev_results[y_train] = {}
            for y_ideal in self.y_cols_ideal:
                results[y_train][y_ideal] = self.data_processor.sum_squared(y_cols_training[y_train], self.df_ideal[y_ideal])
                max_dev_results[y_train][y_ideal] = self.data_processor.abs_deviation(y_cols_training[y_train], self.df_ideal[y_ideal]).max()

        df_results = pd.DataFrame(results)
        df_max_dev = pd.DataFrame(max_dev_results)

        best_ideal = df_results.idxmin()
        print("Best ideal function: ")
        print(best_ideal)

        summary = pd.DataFrame({
            "training_function": df_results.columns,
            "ideal_function": best_ideal.values,
            "deviation": df_results.min().values,
            "max_deviation": [df_max_dev.loc[best_ideal[col], col] for col in df_results.columns]
        })
        return summary

