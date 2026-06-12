from data_processor import DataProcessor


class FunctionProcessor:
    """Base class for function fitting operations."""

    def __init__(self, df_ideal):
        self.df_ideal = df_ideal
        self.data_processor = DataProcessor()
        self.y_cols_ideal = [c for c in df_ideal.columns if c != "x"]