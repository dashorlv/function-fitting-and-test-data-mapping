class DataError(Exception):
    """Exception raised for custom error scenarios.

        Attributes:
            message -- explanation of the error
        """
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

class DataLoadError(DataError):
    """Exception raised for loading data scenarios.

        Attributes:
            message -- explanation of the error
            error_code -- code of the error
        """

    def __init__(self, message, error_code):
        super().__init__(message)
        self.error_code = error_code

    def __str__(self):
        return f"{self.message} (Error Code: {self.error_code})"

class DatabaseError(DataError):
    """Exception raised for database operations errors."""

    def __init__(self, message, db_path):
        super().__init__(message)
        self.db_path = db_path

    def __str__(self):
        return f"{self.message} (Database: {self.db_path})"

