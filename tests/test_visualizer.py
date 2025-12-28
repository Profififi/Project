"""
Unit tests for Visualizer module
"""

import pytest
import pandas as pd
import os
from src.visualizer import Visualizer


@pytest.fixture
def sample_data():
    """Create sample student data for testing"""
    data = {
        "student_id": ["S001", "S001", "S002", "S002", "S003", "S003"],
        "subject": ["Math", "Physics", "Math", "Physics", "Math", "Physics"],
        "score": [85, 90, 75, 80, 95, 92],
    }
    return pd.DataFrame(data)


@pytest.fixture
def temp_output_dir(tmp_path):
    """Create temporary output directory"""
    return str(tmp_path / "test_reports")


def test_visualizer_initialization(sample_data, temp_output_dir):
    """Test Visualizer initialization"""
    visualizer = Visualizer(sample_data, output_dir=temp_output_dir)
    assert visualizer.data is not None
    assert visualizer.output_dir == temp_output_dir
    assert os.path.exists(temp_output_dir)


def test_plot_score_distribution(sample_data, temp_output_dir):
    """Test score distribution plot generation"""
    visualizer = Visualizer(sample_data, output_dir=temp_output_dir)
    filepath = visualizer.plot_score_distribution(save=True)

    assert os.path.exists(filepath)
    assert filepath.endswith("score_distribution.png")


def test_plot_subject_performance(sample_data, temp_output_dir):
    """Test subject performance plot generation"""
    visualizer = Visualizer(sample_data, output_dir=temp_output_dir)
    filepath = visualizer.plot_subject_performance(save=True)

    assert os.path.exists(filepath)
    assert filepath.endswith("subject_performance.png")


def test_plot_top_students(sample_data, temp_output_dir):
    """Test top students plot generation"""
    visualizer = Visualizer(sample_data, output_dir=temp_output_dir)
    filepath = visualizer.plot_top_students(top_n=3, save=True)

    assert os.path.exists(filepath)
    assert filepath.endswith("top_students.png")


def test_plot_score_boxplot(sample_data, temp_output_dir):
    """Test score boxplot generation"""
    visualizer = Visualizer(sample_data, output_dir=temp_output_dir)
    filepath = visualizer.plot_score_boxplot(save=True)

    assert os.path.exists(filepath)
    assert filepath.endswith("score_boxplot.png")


def test_generate_all_plots(sample_data, temp_output_dir):
    """Test generating all plots at once"""
    visualizer = Visualizer(sample_data, output_dir=temp_output_dir)
    plots = visualizer.generate_all_plots()

    assert len(plots) == 4
    for plot in plots:
        assert os.path.exists(plot)
