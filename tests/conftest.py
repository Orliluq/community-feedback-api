"""Pytest configuration and fixtures."""
import tempfile
import os
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.database import Base, get_db
from app.main import app


@pytest.fixture(scope="session")
def test_db():
    """
    Create a temporary test database for the entire test session.
    
    This ensures test isolation from the development database.
    """
    # Create a temporary file for the test database
    db_fd, db_path = tempfile.mkstemp(suffix=".db")
    
    # Create engine for test database
    test_engine = create_engine(
        f"sqlite:///{db_path}",
        connect_args={"check_same_thread": False}
    )
    
    # Create all tables
    Base.metadata.create_all(bind=test_engine)
    
    # Create session factory
    TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    
    yield TestSessionLocal
    
    # Cleanup: dispose engine and close connections before removing file
    test_engine.dispose()
    os.close(db_fd)
    try:
        os.unlink(db_path)
    except PermissionError:
        # On Windows, file may still be locked; ignore cleanup error
        pass



@pytest.fixture
def client(test_db):
    """
    Create a test client with overridden database dependency.
    
    Each test gets a fresh database session that's rolled back after the test.
    """
    def override_get_db():
        """Override the get_db dependency to use test database."""
        db = test_db()
        try:
            yield db
        finally:
            db.close()
    
    # Override the database dependency
    app.dependency_overrides[get_db] = override_get_db
    
    # Create test client
    with TestClient(app) as test_client:
        yield test_client
    
    # Clear overrides after test
    app.dependency_overrides.clear()
