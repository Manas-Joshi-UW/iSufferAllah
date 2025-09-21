import sqlite3
from typing import Optional
from pathlib import Path


connection = sqlite3.connect("pii_user_db.db")

cursor = connection.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT, email TEXT, password TEXT, phone_number TEXT, address TEXT, city TEXT, state TEXT, zip_code TEXT, country TEXT)")

# add a sample user to the database
cursor.execute("INSERT INTO users (first_name, last_name, email, password, phone_number, address, city, state, zip_code, country) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", ("John", "Doe", "john.doe@example.com", "password123", "1234567890", "123 Main St", "Anytown", "CA", "12345", "USA"))

connection.commit()
connection.close()