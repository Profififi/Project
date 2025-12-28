"""
Unit tests for StudentPerformanceAnalyzer module
"""

import pytest
import pandas as pd
from src.analyzer import StudentPerformanceAnalyzer


@pytest.fixture
def sample_data():
    """Create sample student data for testing"""
    data = {
        "student_id": ["S001", "S001", "S001", "S002", "S002", "S002", "S003", "S003"],
        "subject": ["Math", "Physics", "Chemistry", "Math", "Physics", "Chemistry", "Math", "Physics"],
        "score": [85, 90, 88, 55, 60, 58, 95, 92],
    }
    return pd.DataFrame(data)


def test_analyzer_initialization(sample_data):
    """Test analyzer initialization"""
    analyzer = StudentPerformanceAnalyzer(sample_data)
    assert analyzer.data is not None
    assert len(analyzer.data) == 8


def test_calculate_average_by_student(sample_data):
    """Test calculating average score by student"""
    analyzer = StudentPerformanceAnalyzer(sample_data)
    result = analyzer.calculate_average_by_student()

    assert len(result) == 3
    assert "student_id" in result.columns
    assert "score" in result.columns

    # Check S001 average (85+90+88)/3 = 87.67
    s001_avg = result[result["student_id"] == "S001"]["score"].values[0]
    assert abs(s001_avg - 87.67) < 0.1


def test_calculate_average_by_subject(sample_data):
    """Test calculating average score by subject"""
    analyzer = StudentPerformanceAnalyzer(sample_data)
    result = analyzer.calculate_average_by_subject()

    assert len(result) == 3
    assert "subject" in result.columns
    assert "score" in result.columns


def test_identify_struggling_students(sample_data):
    """Test identifying struggling students"""
    analyzer = StudentPerformanceAnalyzer(sample_data)
    struggling = analyzer.identify_struggling_students(threshold=60.0)

    # S002 has average ~57.67, which is below 60
    assert "S002" in struggling
    assert "S001" not in struggling
    assert "S003" not in struggling


def test_identify_top_performers(sample_data):
    """Test identifying top performers"""
    analyzer = StudentPerformanceAnalyzer(sample_data)
    top_performers = analyzer.identify_top_performers(top_n=2)

    assert len(top_performers) == 2
    # S003 should be top performer with ~93.5 average
    assert top_performers.iloc[0]["student_id"] == "S003"


def test_calculate_performance_trends(sample_data):
    """Test calculating performance trends"""
    analyzer = StudentPerformanceAnalyzer(sample_data)
    trends = analyzer.calculate_performance_trends()

    assert "mean" in trends
    assert "median" in trends
    assert "std_dev" in trends
    assert "min" in trends
    assert "max" in trends

    assert trends["min"] == 55
    assert trends["max"] == 95


def test_subject_difficulty_analysis(sample_data):
    """Test subject difficulty analysis"""
    analyzer = StudentPerformanceAnalyzer(sample_data)
    difficulty = analyzer.subject_difficulty_analysis()

    assert len(difficulty) == 3
    assert "subject" in difficulty.columns
    assert "avg_score" in difficulty.columns


def test_generate_report(sample_data):
    """Test comprehensive report generation"""
    analyzer = StudentPerformanceAnalyzer(sample_data)
    report = analyzer.generate_report()

    assert "overall_stats" in report
    assert "top_performers" in report
    assert "struggling_students" in report
    assert "subject_difficulty" in report
    assert report["total_students"] == 3
    assert report["total_subjects"] == 3
