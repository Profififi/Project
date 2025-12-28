"""
Student Performance Analyzer - Core analysis module
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional


class StudentPerformanceAnalyzer:
    """Analyzes student performance data and provides insights"""

    def __init__(self, data: pd.DataFrame):
        """
        Initialize analyzer with student data

        Args:
            data (pd.DataFrame): Student performance data
        """
        self.data = data

    def calculate_average_by_student(self) -> pd.DataFrame:
        """
        Calculate average score for each student

        Returns:
            pd.DataFrame: Student IDs with average scores
        """
        return self.data.groupby("student_id")["score"].mean().reset_index()

    def calculate_average_by_subject(self) -> pd.DataFrame:
        """
        Calculate average score for each subject

        Returns:
            pd.DataFrame: Subjects with average scores
        """
        return self.data.groupby("subject")["score"].mean().reset_index()

    def identify_struggling_students(self, threshold: float = 60.0) -> List[str]:
        """
        Identify students with average score below threshold

        Args:
            threshold (float): Minimum passing score (default: 60.0)

        Returns:
            List[str]: List of student IDs below threshold
        """
        avg_scores = self.calculate_average_by_student()
        struggling = avg_scores[avg_scores["score"] < threshold]
        return struggling["student_id"].tolist()

    def identify_top_performers(self, top_n: int = 5) -> pd.DataFrame:
        """
        Identify top N performing students

        Args:
            top_n (int): Number of top students to return (default: 5)

        Returns:
            pd.DataFrame: Top performing students with average scores
        """
        avg_scores = self.calculate_average_by_student()
        return avg_scores.nlargest(top_n, "score")

    def calculate_performance_trends(self) -> Dict[str, float]:
        """
        Calculate overall performance statistics

        Returns:
            Dict[str, float]: Dictionary with performance metrics
        """
        scores = self.data["score"]

        return {
            "mean": float(scores.mean()),
            "median": float(scores.median()),
            "std_dev": float(scores.std()),
            "min": float(scores.min()),
            "max": float(scores.max()),
            "q1": float(scores.quantile(0.25)),
            "q3": float(scores.quantile(0.75)),
        }

    def subject_difficulty_analysis(self) -> pd.DataFrame:
        """
        Analyze subject difficulty based on average scores and variance

        Returns:
            pd.DataFrame: Subjects ranked by difficulty
        """
        subject_stats = self.data.groupby("subject")["score"].agg(
            ["mean", "std", "count"]
        ).reset_index()

        subject_stats.columns = ["subject", "avg_score", "std_dev", "count"]
        subject_stats = subject_stats.sort_values("avg_score")

        return subject_stats

    def student_consistency_analysis(self) -> pd.DataFrame:
        """
        Analyze student performance consistency across subjects

        Returns:
            pd.DataFrame: Students with consistency metrics
        """
        student_stats = self.data.groupby("student_id")["score"].agg(
            ["mean", "std", "count"]
        ).reset_index()

        student_stats.columns = ["student_id", "avg_score", "std_dev", "subjects_taken"]

        # Lower std_dev means more consistent performance
        student_stats = student_stats.sort_values("std_dev")

        return student_stats

    def generate_report(self) -> Dict:
        """
        Generate comprehensive analysis report

        Returns:
            Dict: Complete performance analysis
        """
        return {
            "overall_stats": self.calculate_performance_trends(),
            "top_performers": self.identify_top_performers().to_dict("records"),
            "struggling_students": self.identify_struggling_students(),
            "subject_difficulty": self.subject_difficulty_analysis().to_dict("records"),
            "total_students": self.data["student_id"].nunique(),
            "total_subjects": self.data["subject"].nunique(),
        }
