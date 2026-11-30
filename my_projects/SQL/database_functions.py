import database_config 
from contextlib import closing

def initialize_database():
    """Initialize the database by creating the necessary table if it doesn't exist."""
    with closing(database_config.get_connection()) as connection:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS my_table (
                        id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, 
                        name VARCHAR(100) NOT NULL, 
                        age INT NOT NULL
                    )
                """)

def add_user(name, age):
    """Add a new user to the database.

    Args:
        name: The name of the user.
        age: The age of the user.
    
    Returns:
        None
    """
    with closing(database_config.get_connection()) as connection:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO my_table (name, age) VALUES (%s, %s)",
                    (name, age)
                )


def show_users():
    """Retrieve and print all users from the database with column names.
    
    Args:
        None
    
    Returns:
        List of the column names.
        List of tuples containing the user data.
    """
    with closing(database_config.get_connection()) as connection:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM my_table")

                columns = []
                for column in cursor.description:
                    columns.append(column.name)
                print(columns)

                rows = cursor.fetchall()
                print("hola")
                print(rows)
                print(type(rows))
                for row in rows:
                    print(row)

                return columns, rows

def delete_user(name):
    """Delete a user from the database.

    Args:
        name: The name of the user.
    
    Returns:
        None
    """
    with closing(database_config.get_connection()) as connection:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM my_table WHERE name = %s",
                    (name,)
                )