"""Module providing deviation calculation utilities for function fitting."""

class DataProcessor:
    """Base class for computing deviations between training and ideal functions."""

    def __init__(self):
        """Initialize the DataProcessor."""
        pass

    def deviation(self, y_train_col, y_ideal_col):
        """Calculate the deviation between training and ideal functions.
        Args:
            y_train_col: a sub-set of pandas dataframe containing the training data for y-columns
            y_ideal_col: a sub-set pandas dataframe containing the ideal data for y-columns
        Returns: a pandas dataframe containing the deviation between training and ideal functions
            """
        deviation = y_train_col - y_ideal_col
        return deviation

    def deviation_squared(self, y_train_col, y_ideal_col):
        """Calculate the squared deviation between training and ideal functions.
        Args:
            y_train_col: a sub-set of pandas dataframe containing the training data for y-columns
            y_ideal_col: a sub-set pandas dataframe containing the ideal data for y-columns
        Returns: a pandas dataframe containing the squared deviation between training and ideal functions
        """
        deviation_squared = (self.deviation(y_train_col, y_ideal_col)) ** 2
        return deviation_squared

    def sum_squared(self, y_train_col, y_ideal_col):
        """Calculate the sum squared deviation between training and ideal functions.
        Args:
            y_train_col: a sub-set of pandas dataframe containing the training data for y-columns
            y_ideal_col: a sub-set pandas dataframe containing the ideal data for y-columns
        Returns: a pandas dataframe containing the squared deviation between training and ideal functions
        """
        return self.deviation_squared(y_train_col, y_ideal_col).sum()

    def abs_deviation(self, y_train_col, y_ideal_col):
        """Calculate the absolute deviation between training and ideal functions.
        Args:
            y_train_col: a sub-set of pandas dataframe containing the training data for y-columns
            y_ideal_col: a sub-set pandas dataframe containing the ideal data for y-columns
        Returns: a pandas dataframe containing the absolute deviation between training and ideal functions
        """
        deviation = self.deviation(y_train_col, y_ideal_col)
        return abs(deviation)

