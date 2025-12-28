"""
Student Performance Analyzer
Main module for analyzing student performance data
"""

__version__ = "1.0.0"
__author__ = "Student"

from .analyzer import StudentPerformanceAnalyzer
from .data_loader import DataLoader
from .visualizer import Visualizer

__all__ = ["StudentPerformanceAnalyzer", "DataLoader", "Visualizer"]
