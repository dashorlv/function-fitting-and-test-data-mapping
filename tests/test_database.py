import unittest

import pandas as pd

from database import Database


class TestDatabase(unittest.TestCase):
    df = pd.DataFrame({
        "x": [1.0, 2.0, 3.0, 4.0, 5.0],
        "y": [1.2, 3.4, 5.6, 7.8, 9.1]
    })

    db = Database("test_database.db")

    def test_insert_and_select(self):
        self.db.insert_into_table("test_table", self.df)
        result = self.db.select_data("test_table")
        self.assertEqual(len(result), 5)

    def test_get_table(self):
        self.db.insert_into_table("test_table", self.df)
        result = self.db.get_table("test_table")
        self.assertIsInstance(result, pd.DataFrame)

if __name__ == "__main__":
    unittest.main()