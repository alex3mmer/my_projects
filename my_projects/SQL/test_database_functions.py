import database_functions as dbf
import pytest

print("Entering testing mode for SQL Database program...")

@pytest.fixture
def mock_db_connection(mocker):
    """Fixture to create a mock database connection."""

    mock_connection = mocker.MagicMock()
    mocker.patch(
        "database_functions.database_config.get_connection",
        return_value = mock_connection
    )

    return mock_connection

@pytest.fixture
def mock_db_cursor(mocker, mock_db_connection):
    """Fixture to create a mock database cursor."""

    mock_connection = mock_db_connection
    mock_cursor = mock_connection.cursor.return_value.__enter__.return_value

    mock_cursor.description = [
        mocker.MagicMock(),
        mocker.MagicMock(),
        mocker.MagicMock()
    ]

    mock_cursor.description[0].name = "id"
    mock_cursor.description[1].name = "name"
    mock_cursor.description[2].name = "age"

    mock_cursor.fetchall.return_value = [
        (1, "Alice", 25),
        (2, "Bob", 30)
    ]

    return mock_cursor

def test_add_user(mock_db_cursor):
    """Tests query to add a user."""
    
    mock_cursor = mock_db_cursor

    dbf.add_user("Ana", 21)

    # Check that a query to add a user was executed
    mock_cursor.execute.assert_called_once_with(
        "INSERT INTO my_table (name, age) VALUES (%s, %s)",
        ("Ana", 21)
    )
    
def test_show_users(capsys, mock_db_cursor):
    """Tests query to show all users."""
    mock_cursor = mock_db_cursor

    columns, users = dbf.show_users()

    captured = capsys.readouterr()

    # Check that a query to retrieve all the users was executed
    mock_cursor.execute.assert_called_once_with("SELECT * FROM my_table")

    # Check that the printed output contains the expected column names and user data
    assert "id" in captured.out
    assert "name" in captured.out
    assert "age" in captured.out

    assert "1" in captured.out
    assert "Alice" in captured.out
    assert "25" in captured.out

    assert "2" in captured.out
    assert "Bob" in captured.out
    assert "30" in captured.out

    # Check that the returned users match the expected data
    assert columns == ["id", "name", "age"]
    assert users == [
        (1, "Alice", 25),
        (2, "Bob", 30)
    ]

def test_delete_user(mock_db_cursor):
    """Tests query to delete a user."""
    
    mock_cursor = mock_db_cursor

    dbf.delete_user("Alice")

    # Check that a query to delete a user was executed
    mock_cursor.execute.assert_called_once_with(
        "DELETE FROM my_table WHERE name = %s",
        ("Alice",)
    )
