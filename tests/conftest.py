"""
Shared pytest fixtures and configuration for the test suite.
"""
import pytest
import tempfile
import os
from pathlib import Path
from unittest.mock import MagicMock, patch


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


@pytest.fixture
def temp_file(temp_dir):
    """Create a temporary file for testing."""
    temp_file = temp_dir / "test_file.txt"
    temp_file.write_text("test content")
    yield temp_file


@pytest.fixture
def mock_config():
    """Provide a mock configuration object."""
    return {
        "debug": False,
        "log_level": "INFO",
        "timeout": 30,
        "max_retries": 3
    }


@pytest.fixture
def sample_data():
    """Provide sample data for testing."""
    return {
        "users": [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"}
        ],
        "products": [
            {"id": 1, "name": "Widget", "price": 10.99},
            {"id": 2, "name": "Gadget", "price": 25.50}
        ]
    }


@pytest.fixture
def mock_requests():
    """Mock requests library for HTTP testing."""
    with patch('requests.get') as mock_get, \
         patch('requests.post') as mock_post, \
         patch('requests.put') as mock_put, \
         patch('requests.delete') as mock_delete:
        
        yield {
            'get': mock_get,
            'post': mock_post,
            'put': mock_put,
            'delete': mock_delete
        }


@pytest.fixture
def mock_file_system():
    """Mock file system operations."""
    with patch('builtins.open') as mock_open, \
         patch('os.path.exists') as mock_exists, \
         patch('os.makedirs') as mock_makedirs:
        
        yield {
            'open': mock_open,
            'exists': mock_exists,
            'makedirs': mock_makedirs
        }


@pytest.fixture
def env_vars():
    """Manage environment variables for testing."""
    original_env = dict(os.environ)
    
    def set_env(**kwargs):
        os.environ.update(kwargs)
    
    def unset_env(*keys):
        for key in keys:
            os.environ.pop(key, None)
    
    yield {
        'set': set_env,
        'unset': unset_env
    }
    
    # Restore original environment
    os.environ.clear()
    os.environ.update(original_env)


@pytest.fixture(scope="session")
def test_database():
    """Create a test database for integration tests."""
    # This would typically create a test database
    # For now, return a mock database connection
    db = MagicMock()
    db.connection = "test_connection"
    yield db
    # Cleanup would go here


@pytest.fixture
def capture_logs():
    """Capture log output for testing."""
    import logging
    from io import StringIO
    
    log_capture = StringIO()
    handler = logging.StreamHandler(log_capture)
    logger = logging.getLogger()
    logger.addHandler(handler)
    logger.setLevel(logging.DEBUG)
    
    yield log_capture
    
    logger.removeHandler(handler)


@pytest.fixture(autouse=True)
def reset_singletons():
    """Reset singleton instances between tests."""
    # This fixture would reset any singleton patterns
    # that might interfere between tests
    yield
    # Reset logic would go here