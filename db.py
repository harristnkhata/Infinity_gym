import mysql.connector

def db_connect():
    """Create and return a database connection."""
    try:
        conn = mysql.connector.connect(
            host="localhost",       # XAMPP default
            user="root",            # XAMPP default username
            password="",            # password
            database="infinity_gym"  # database name
        )
        return conn
    except mysql.connector.Error as e:
        print(f"Database connection error: {e}")
        return None
