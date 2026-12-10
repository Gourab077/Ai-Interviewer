"""Local account storage and password verification for the Streamlit app."""

import hashlib
import hmac
import re
import secrets
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Generator


DATABASE_PATH = Path(__file__).resolve().parents[1] / ".data" / "accounts.sqlite3"
PASSWORD_ITERATIONS = 600_000
PASSWORD_MIN_LENGTH = 10
PASSWORD_MAX_LENGTH = 128
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+$")


class AccountError(ValueError):
    """Expected account input or registration error."""


def normalize_email(email: str) -> str:
    normalized = email.strip().casefold()
    if len(normalized) > 254 or not EMAIL_PATTERN.fullmatch(normalized):
        raise AccountError("Enter a valid email address.")
    return normalized


def validate_password(password: str) -> None:
    if len(password) < PASSWORD_MIN_LENGTH:
        raise AccountError(
            f"Use a password with at least {PASSWORD_MIN_LENGTH} characters."
        )
    if len(password) > PASSWORD_MAX_LENGTH:
        raise AccountError(
            f"Use a password with no more than {PASSWORD_MAX_LENGTH} characters."
        )


@contextmanager
def _database_connection() -> Generator[sqlite3.Connection, None, None]:
    connection = sqlite3.connect(str(DATABASE_PATH), timeout=10)
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialize_database() -> None:
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with _database_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS accounts (
                email TEXT PRIMARY KEY COLLATE NOCASE,
                password_salt BLOB NOT NULL,
                password_hash BLOB NOT NULL,
                password_iterations INTEGER NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def _password_hash(password: str, salt: bytes, iterations: int) -> bytes:
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        iterations,
        dklen=32,
    )


def create_account(email: str, password: str) -> str:
    normalized_email = normalize_email(email)
    validate_password(password)
    initialize_database()

    salt = secrets.token_bytes(16)
    password_hash = _password_hash(password, salt, PASSWORD_ITERATIONS)
    try:
        with _database_connection() as connection:
            connection.execute(
                """
                INSERT INTO accounts (
                    email, password_salt, password_hash, password_iterations
                )
                VALUES (?, ?, ?, ?)
                """,
                (normalized_email, salt, password_hash, PASSWORD_ITERATIONS),
            )
    except sqlite3.IntegrityError as exc:
        raise AccountError("An account with this email already exists.") from exc
    return normalized_email


def authenticate_user(email: str, password: str) -> str | None:
    try:
        normalized_email = normalize_email(email)
    except AccountError:
        return None
    if not password or len(password) > PASSWORD_MAX_LENGTH:
        return None

    initialize_database()
    with _database_connection() as connection:
        row = connection.execute(
            """
            SELECT password_salt, password_hash, password_iterations
            FROM accounts
            WHERE email = ?
            """,
            (normalized_email,),
        ).fetchone()

    if row is None:
        return None

    salt, stored_hash, iterations = row
    candidate_hash = _password_hash(password, salt, iterations)
    if not hmac.compare_digest(candidate_hash, stored_hash):
        return None
    return normalized_email
