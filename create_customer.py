import mysql.connector

connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="sdv_user",
    password="testpass123",
    database="sdv_db"
)

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customer (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    city VARCHAR(50),
    age INT,
    purchase_amount DECIMAL(12,2)
)
""")

customers = [
    (1, "Rahul", "Hyderabad", 28, 15000),
    (2, "Priya", "Bangalore", 25, 22000),
    (3, "Amit", "Chennai", 32, 18000),
    (4, "Sneha", "Hyderabad", 27, 25000),
    (5, "Ravi", "Mumbai", 35, 12000),
    (6, "Neha", "Bangalore", 29, 30000),
    (7, "Kiran", "Chennai", 31, 16000),
    (8, "Pooja", "Hyderabad", 26, 21000),
    (9, "Arjun", "Mumbai", 34, 27000),
    (10, "Divya", "Bangalore", 30, 19000)
]

cursor.executemany("""
INSERT INTO customer
(customer_id, customer_name, city, age, purchase_amount)
VALUES (%s, %s, %s, %s, %s)
""", customers)

connection.commit()

print("Customer table created and 10 records inserted successfully")

cursor.close()
connection.close()
