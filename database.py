"""Module for managing a SQLite database via SQLAlchemy."""

import pandas as pd
import sqlalchemy as db
from sqlalchemy import create_engine

from exceptions.data_exceptions import DatabaseError


class Database:
    """Handles creation, insertion, and retrieval of database tables."""

    def __init__(self, db_path):
        """Initialize the Database connection.

        Args:
            db_path: Path to the SQLite database file.
        """
        self.db_path = db_path
        self.engine = create_engine("sqlite:///{}".format(db_path))
        try:
            self.conn = self.engine.connect()
        except Exception as e:
            raise DatabaseError("Cannot connect to {}".format(self.db_path), self.db_path) from e

        self.meta_data = db.MetaData()

    def insert_into_table(self, table_name, data):
        """Insert data into table.
        Args:
            table_name: Name of the table to insert data into.
            data: Data to insert into table.
        """
        print("Inserting data into table {}".format(table_name))
        try:
            data.to_sql(table_name, self.engine, if_exists="replace")
        except Exception as e:
            raise DatabaseError("Table {} does not exist in {}".format(table_name, self.db_path), self.db_path) from e

    def select_data(self, table_name):
        """Select data from table.
        Args:
            table_name: Name of the table to select data from.
        Returns:
            Selected data from table.
        """

        print("Selecting data from table {}".format(table_name))
        try:
            self.meta_data.reflect(self.engine)
            table = self.meta_data.tables[table_name]
        except KeyError:
            raise DatabaseError("Table {} does not exist in {}".format(table_name, self.db_path), self.db_path)
        except Exception as e:
            raise DatabaseError(str(e), self.db_path) from e

        select_query = db.select(table).limit(5)
        result = self.conn.execute(select_query).fetchall()
        for row in result:
            print(row)
        return result

    def get_table(self, table_name):
        """Get data from table.
        Args:
            table_name: Name of the table to get from database and load to pandas df.
        Returns:
            Dataframe with selected data from table.
        """
        try :
            return pd.read_sql_table(table_name, self.engine, index_col="index")
        except ValueError:
            raise DatabaseError("Table {} does not exist in {}".format(table_name, self.db_path), self.db_path)
        except Exception as e:
            raise DatabaseError(str(e), self.db_path) from e