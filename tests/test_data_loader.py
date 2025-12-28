"""
Unit tests for DataLoader module
"""

import pytest
import pandas as pd
import os
from src.data_loader import DataLoader


@pytest.fixture
def sample_csv_file(tmp_path):
    """Create a temporary CSV file for testing"""
    data = {
        "student_id": ["S001", "S001", "S002", "S002"],
        "subject": ["Math", "Physics", "Math", "Physics"],
        "score": [85, 90, 75, 80],
    }
    df = pd.DataFrame(data)
    file_path = tmp_path / "test_data.csv"
    df.to_csv(file_path, index=False)
    return str(file_path)


def test_data_loader_initialization(sample_csv_file):
    """Test DataLoader initialization"""
    loader = DataLoader(sample_csv_file)
    assert loader.filepath == sample_csv_file
    assert loader.data is None


def test_load_data_success(sample_csv_file):
    """Test successful data loading"""
    loader = DataLoader(sample_csv_file)
    data = loader.load_data()
    assert isinstance(data, pd.DataFrame)
    assert len(data) == 4
    assert "student_id" in data.columns


def test_load_data_file_not_found():
    """Test loading from non-existent file"""
    loader = DataLoader("nonexistent_file.csv")
    with pytest.raises(FileNotFoundError):
        loader.load_data()


def test_validate_data_success(sample_csv_file):
    """Test data validation with valid data"""
    loader = DataLoader(sample_csv_file)
    loader.load_data()
    assert loader.validate_data() is True


def test_validate_data_no_data_loaded():
    """Test validation without loading data first"""
    loader = DataLoader("dummy.csv")
    with pytest.raises(ValueError, match="No data loaded"):
        loader.validate_data()


def test_get_summary(sample_csv_file):
    """Test summary statistics"""
    loader = DataLoader(sample_csv_file)
    loader.load_data()
    summary = loader.get_summary()

    assert summary["total_students"] == 2
    assert summary["total_subjects"] == 2
    assert summary["total_records"] == 4
    assert summary["average_score"] == 82.5
