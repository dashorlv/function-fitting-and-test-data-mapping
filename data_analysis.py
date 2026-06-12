"""Module for exploratory data analysis and summary statistics."""

import pandas as pd


class DataAnalyser:
    """Provides descriptive statistics and overview of datasets."""

    def __init__(self):
        """Initialize the DataAnalyser."""
        pass

    def describe_data(self, df, table_name):
        """Describe the dataset and its statistics.
        Args:
            df: a pandas dataframe
            table_name: a string representing the table name
        """
        print("\ndescribe data for {}".format(table_name))
        print("\nrows,columns: \n{}".format(df.shape))
        print("\nindex: \n{}".format(df.index))
        print("\ncolumns: \n{}".format(df.columns))
        print("\nsummary statistics: \n{}".format(df.describe()))

    def grouped_stats(self, df, col_to_group, stats_col):
        """Describe the dataset and its statistics.
        Args:
            df: a pandas dataframe
        """
        print(df.groupby([col_to_group]).agg({stats_col: ['max', 'min', 'mean', 'count']}))
