import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "14@prachu#2006",
    database = "newdatabase"
    )

    if connection.is_connected():
        cursor = connection.cursor()


    # cursor.execute("CREATE DATABASE IF NOT EXISTS newdatabase")
    # print("Database connected successfully")

    # create_table_query = """CREATE TABLE IF NOT EXISTS users(
    #    id INT AUTO_INCREMENT  PRIMARY KEY,
    #    name VARCHAR(100) NOT NULL,
    #    email VARCHAR(100) UNIQUE NOT NULL,
    #    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    # )"""
    # cursor.execute(create_table_query)
    # print("table created successfully")

    ##   DROPPING TABLE   ##
    drop_query = "DROP TABLE IF EXISTS users"
    cursor.execute(drop_query)
    print("Table dropped successfully")

    ##  DROPPING SCHEMA    ##
    drop_schema = "DROP SCHEMA IF EXISTS newdatabase"
    cursor.execute(drop_schema)
    print("schema dropped successfully")


except Error as e:
  print(f"Error is occured - {e}")


finally:
   if 'connection' in locals() and connection.is_connected():
      cursor.close()
      connection.close()
      print("connection closed")
