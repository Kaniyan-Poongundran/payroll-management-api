import pyodbc
from dotenv import load_dotenv
import os

load_dotenv()
class Database:
    def __init__(self):
        self.DB_SERVER = os.getenv("DB_SERVER")
        self.DB_NAME = os.getenv("DB_NAME")
        self.DB_TRUSTED = os.getenv("DB_TRUSTED")
        self.DB_DRIVER = os.getenv("DB_DRIVER")

    def get_connection(self):
        connection = (f"Driver={self.DB_DRIVER};"
                      f"Database={self.DB_NAME};"
                      f"Trusted_Connection={self.DB_TRUSTED};"
                      f"Server={self.DB_SERVER};"
        )
        try:
            conn = pyodbc.connect(connection)
            return conn
        except pyodbc.Error as e:
            raise e

DB = Database()
