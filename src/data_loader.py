"""
Data Loader module for reading and preprocessing student data
"""

import pandas as pd
import os


class DataLoader:
    """Loads and preprocesses student performance data from CSV files"""

    def __init__(self, filepath):
        """
        Initialize DataLoader with file path

        Args:
            filepath (str): Path to CSV file with student data
        """
        self.filepath = filepath
        self.data = None

    def load_data(self):
        """
        Load data from CSV file

        Returns:
            pd.DataFrame: Loaded student data

        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If data format is invalid
        """
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"File not found: {self.filepath}")

        try:
            self.data = pd.read_csv(self.filepath)
        except Exception as e:
            raise ValueError(f"Error reading CSV file: {str(e)}")

        return self.data

    def validate_data(self):
        """
        Validate that data has required columns

        Returns:
            bool: True if data is valid

        Raises:
            ValueError: If required columns are missing
        """
        if self.data is None:
            raise ValueError("No data loaded. Call load_data() first.")

        required_columns = ["student_id", "subject", "score"]
        missing_columns = [col for col in required_columns if col not in self.data.columns]

        if missing_columns:
            raise ValueError(f"Missing required columns: {missing_columns}")

        return True

    def get_data(self):
        """
        Get loaded data

        Returns:
            pd.DataFrame: Student data
        """
        return self.data

    def get_summary(self):
        """
        Get basic summary of the data

        Returns:
            dict: Summary statistics
        """
        if self.data is None:
            return {}

        return {
            "total_students": self.data["student_id"].nunique(),
            "total_subjects": self.data["subject"].nunique(),
            "total_records": len(self.data),
            "average_score": self.data["score"].mean(),
        }
