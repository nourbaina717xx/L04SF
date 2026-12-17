import sqlite3
import importlib
import exercise4


def test_check_admin(monkeypatch):
    monkeypatch.setenv("ADMIN_PASSWORD", "test_password")
    importlib.reload(exercise4)

    assert exercise4.check_admin("test_password") is True
    assert exercise4.check_admin("wrong_password") is False
    assert exercise4.check_admin("") is False


def test_find_user():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT)")
    db.execute("INSERT INTO users VALUES (?)", ("Alice",))

    assert exercise4.find_user(db, "Alice") == ("Alice",)
    assert exercise4.find_user(db, "Unknown") is None
    assert exercise4.find_user(db, "O'Brien") is None

    db.close()
