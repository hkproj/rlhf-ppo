"""
Validation tests to ensure the testing infrastructure is working correctly.
"""
import pytest
import sys
from pathlib import Path


class TestSetupValidation:
    """Test class to validate the testing infrastructure setup."""
    
    def test_python_version(self):
        """Test that Python version is compatible."""
        assert sys.version_info >= (3, 8), "Python 3.8 or higher is required"
    
    def test_pytest_working(self):
        """Test that pytest is working correctly."""
        assert True, "pytest is working"
    
    def test_project_structure(self):
        """Test that the project structure is correct."""
        project_root = Path(__file__).parent.parent
        
        # Check that important files exist
        assert (project_root / "pyproject.toml").exists()
        assert (project_root / "tests").exists()
        assert (project_root / "tests" / "__init__.py").exists()
        assert (project_root / "tests" / "conftest.py").exists()
    
    def test_fixtures_available(self, temp_dir, mock_config, sample_data):
        """Test that common fixtures are available and working."""
        # Test temp_dir fixture
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Test mock_config fixture
        assert isinstance(mock_config, dict)
        assert "debug" in mock_config
        
        # Test sample_data fixture
        assert isinstance(sample_data, dict)
        assert "users" in sample_data
        assert "products" in sample_data
    
    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit marker is working."""
        assert True
    
    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration marker is working."""
        assert True
    
    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow marker is working."""
        assert True
    
    def test_mock_functionality(self, mocker):
        """Test that pytest-mock is working."""
        mock_function = mocker.Mock(return_value="mocked")
        result = mock_function()
        assert result == "mocked"
        mock_function.assert_called_once()
    
    def test_coverage_integration(self):
        """Test that coverage is working (this test will be covered)."""
        def dummy_function():
            return "covered"
        
        result = dummy_function()
        assert result == "covered"