import sqlite3

connection = sqlite3.connect('ecommerce.db', check_same_thread=False)
cursor = connection.cursor()

print("Database connected successfully!") 