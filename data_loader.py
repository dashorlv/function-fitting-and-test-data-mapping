"""Module for loading data from CSV files into pandas dataframe """

import pandas as pd

from exceptions.data_exceptions import DataLoadError, DataError


class DataLoader:
    """Loads datasets from CSV files."""

    def __init__(self):
        """Initialize class DataLoader"""
        pass


    def load_data_into_df(self, file_path):
        """Load data into pandas dataframe.
        Args:
            file_path: a path of the file to be loaded from project root folder (ex. "dataset/train.csv")
        Returns:
             dataframe
        """

        print("df from {}:".format(file_path))
        try:
            df = pd.read_csv(file_path, sep = ",")
        except FileNotFoundError:
            raise DataLoadError("File {} not found, please make sure the file path is correct".format(file_path), error_code=404)
        except Exception as e:
            raise DataError(f"Error loading file: {file_path} - {e}") from e
        print(df)
        print(list(df.columns))
        return df