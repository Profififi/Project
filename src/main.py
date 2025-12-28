"""
Main entry point for Student Performance Analyzer
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data_loader import DataLoader
from src.analyzer import StudentPerformanceAnalyzer
from src.visualizer import Visualizer
import json


def main():
    """Main function to run the analyzer"""
    
    # Default data file
    data_file = "data/sample_student_data.csv"
    
    # Check if custom data file provided
    if len(sys.argv) > 1:
        data_file = sys.argv[1]
    
    print("=" * 60)
    print("Student Performance Analyzer".center(60))
    print("=" * 60)
    print()
    
    # Load data
    print(f"Loading data from: {data_file}")
    loader = DataLoader(data_file)
    
    try:
        data = loader.load_data()
        loader.validate_data()
        print("[OK] Data loaded successfully")
        print()
        
        # Print data summary
        summary = loader.get_summary()
        print("Data Summary:")
        print(f"  Total Students: {summary['total_students']}")
        print(f"  Total Subjects: {summary['total_subjects']}")
        print(f"  Total Records: {summary['total_records']}")
        print(f"  Average Score: {summary['average_score']:.2f}")
        print()
        
    except Exception as e:
        print(f"[ERROR] Error loading data: {str(e)}")
        return 1
    
    # Analyze data
    print("Analyzing student performance...")
    analyzer = StudentPerformanceAnalyzer(data)
    
    # Generate report
    report = analyzer.generate_report()
    
    print()
    print("=" * 60)
    print("Analysis Results".center(60))
    print("=" * 60)
    print()
    
    print("Overall Statistics:")
    for key, value in report["overall_stats"].items():
        print(f"  {key.replace('_', ' ').title()}: {value:.2f}")
    print()
    
    print("Top 5 Performers:")
    for i, student in enumerate(report["top_performers"], 1):
        print(f"  {i}. Student {student['student_id']}: {student['score']:.2f}")
    print()
    
    print(f"Struggling Students (< 60): {len(report['struggling_students'])}")
    if report["struggling_students"]:
        print(f"  Students: {', '.join(report['struggling_students'][:5])}")
    print()
    
    print("Subject Difficulty (easiest to hardest):")
    for i, subject in enumerate(report["subject_difficulty"][:5], 1):
        print(f"  {i}. {subject['subject']}: {subject['avg_score']:.2f}")
    print()
    
    # Generate visualizations
    print("Generating visualizations...")
    visualizer = Visualizer(data)
    plots = visualizer.generate_all_plots()
    print(f"[OK] Generated {len(plots)} visualization(s)")
    print(f"  Saved to: {os.path.abspath('reports/')}")
    print()
    
    # Save report to JSON
    report_file = "reports/analysis_report.json"
    with open(report_file, "w") as f:
        json.dump(report, f, indent=2)
    print(f"[OK] Full report saved to: {os.path.abspath(report_file)}")
    print()
    
    print("=" * 60)
    print("Analysis Complete!".center(60))
    print("=" * 60)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
