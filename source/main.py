import mysql.connector
import db
import config
import crypto_utils

conn = mysql.connector.connect(**config.my_db_dict)

print("Connected successfully!")
conn.close()

