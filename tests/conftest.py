"""Pytest configuration ensuring tests always run against isolated in-memory SQLite."""
import asyncio
import os

os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///:memory:"

import pytest_asyncio  # noqa: E402


@pytest_asyncio.fixture(autouse=True)
async def _dispose_async_engine():
    """Dispose the loop-bound SQLAlchemy engine before pytest-asyncio closes the event loop."""
    yield
    import ragbench.db.session as db_session

    if db_session._engine_loop_pair is not None:
        engine, loop = db_session._engine_loop_pair
        if loop is asyncio.get_running_loop():
            await engine.dispose()
            db_session._engine_loop_pair = None
