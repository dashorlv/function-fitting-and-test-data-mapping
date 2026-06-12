"""Module for mapping test data points to the best-fit ideal functions."""

from math import sqrt

import pandas as pd

from function_processor import FunctionProcessor


class FunctionTestMapper(FunctionProcessor):
    """Maps test data to ideal functions using the sqrt(2) deviation threshold."""

    def __init__(self, df_train, df_ideal, summary_df):
        """Initialize the TestFunctionMapper.

        Args:
            df_train: DataFrame with test data (x, y columns).
            df_ideal: DataFrame with selected ideal functions (x + chosen y columns).
            summary_df: DataFrame with selected ideal function names and their max deviations.
        """
        super().__init__(df_ideal)
        self.df_train = df_train
        # self.df_ideal = df_ideal
        self.summary_df = summary_df
        # self.data_processor = DataProcessor()

    def map_test_points(self):
        """Maps test data to ideal functions line-by-line using the sqrt(2) deviation threshold.
        Each test x-y pair is processed individually and mapped to the ideal function with the
        smallest deviation, provided the deviation does not exceed sqrt(2) * max training deviation.
        Returns:
            # Tuple of (intermediate_results, results) DataFrames.
            # intermediate_results: all deviation checks for every test point × ideal function.
            results: only test points that passed the threshold, with columns x, y, Delta Y, No. of ideal func.
        """
        # y_cols_ideal = [c for c in self.df_ideal.columns if c != "x"]
        max_deviations = dict(zip(self.summary_df["ideal_function"], self.summary_df["max_deviation"]))

        intermediate_results = []
        results = []
        rejected = 0
        no_x_match = 0
        for _, row in self.df_train.iterrows():
            x_test, y_test = row["x"], row["y"]
            ideal_row = self.df_ideal.loc[self.df_ideal["x"] == x_test]

            if ideal_row.empty:
                no_x_match += 1
                continue

            best_func = None
            best_delta = None

            for y_ideal in self.y_cols_ideal:
                y_ideal_val = ideal_row[y_ideal].values[0]
                delta = self.data_processor.abs_deviation( y_test, y_ideal_val)
                threshold = sqrt(2) * max_deviations[y_ideal]
                is_within_threshold = delta <= threshold

                intermediate_results.append({
                    "x": x_test,
                    "y": y_test,
                    "y_ideal": y_ideal_val,
                    "delta": delta,
                    "ideal_function": y_ideal,
                    "max_deviation": max_deviations[y_ideal],
                    "threshold": threshold,
                    "is_within_threshold": is_within_threshold,
                })

                if is_within_threshold:
                    if best_delta is None or delta < best_delta:
                        best_func = y_ideal
                        best_delta = delta

            if best_func is not None:
                results.append({
                    "x": x_test,
                    "y": y_test,
                    "Delta Y": best_delta,
                    "No. of ideal func": best_func,
                })
            else:
                rejected += 1

        print("Intermediate dataframe shows all y-values and deviations for all mapped x-values.")
        print(pd.DataFrame(intermediate_results).sort_values(by=["x"]).tail(30))

        print(f"Mapped: {len(results)}, Rejected (threshold exceeded): {rejected}, No x-match: {no_x_match}")
        # return (pd.DataFrame(intermediate_results),
        return pd.DataFrame(results)