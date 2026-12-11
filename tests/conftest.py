"""Pytest configuration ensuring tests always run against isolated in-memory SQLite."""
import os

os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///:memory:"
