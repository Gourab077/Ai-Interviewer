import sqlite3

import pytest

from src import auth_service
from src.auth_service import AccountError, authenticate_user, create_account


def test_accounts_are_persisted_and_passwords_are_hashed(tmp_path, monkeypatch):
    database_path = tmp_path / "accounts.sqlite3"
    monkeypatch.setattr(auth_service, "DATABASE_PATH", database_path)

    account_email = create_account(" Student@Example.com ", "correct-horse-42")

    assert account_email == "student@example.com"
    assert authenticate_user("STUDENT@example.com", "correct-horse-42") == account_email
    assert authenticate_user(account_email, "wrong-password") is None
    assert authenticate_user("other@example.com", "correct-horse-42") is None

    with sqlite3.connect(str(database_path)) as connection:
        salt, stored_hash = connection.execute(
            "SELECT password_salt, password_hash FROM accounts WHERE email = ?",
            (account_email,),
        ).fetchone()

    assert len(salt) == 16
    assert stored_hash != b"correct-horse-42"


def test_duplicate_email_is_case_insensitive(tmp_path, monkeypatch):
    monkeypatch.setattr(auth_service, "DATABASE_PATH", tmp_path / "accounts.sqlite3")
    create_account("student@example.com", "correct-horse-42")

    with pytest.raises(AccountError, match="already exists"):
        create_account("STUDENT@example.com", "another-secure-password")


@pytest.mark.parametrize(
    ("email", "password", "message"),
    [
        ("not-an-email", "correct-horse-42", "valid email"),
        ("student@example.com", "short", "at least 10"),
    ],
)
def test_account_creation_validates_credentials(email, password, message):
    with pytest.raises(AccountError, match=message):
        create_account(email, password)
