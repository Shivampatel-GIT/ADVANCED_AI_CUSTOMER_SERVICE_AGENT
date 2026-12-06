from database.connection import get_connection
from database.connection import get_connection, initialize_database

def seed_database():

    initialize_database()

    conn = get_connection()
    cursor = conn.cursor()

    customers = [
        ("C101", "Rahul Sharma",
         "rahul@example.com", "9876543210")
    ]

    orders = [
        ("ORD1001", "C101", "Laptop", 55000, "DELIVERED", 1),
        ("ORD1002", "C101", "Headphones", 2500, "SHIPPED", 0)
    ]

    cursor.executemany("""
        INSERT OR REPLACE INTO customers
        (customer_id, name, email, phone)
        VALUES (?, ?, ?, ?)
    """, customers)

    cursor.executemany("""
        INSERT OR REPLACE INTO orders
        (order_id, customer_id, product, amount, status, damaged)
        VALUES (?, ?, ?, ?, ?, ?)
    """, orders)

    conn.commit()
    conn.close()

    print("Sample database created successfully!")


if __name__ == "__main__":
    seed_database()