"""
Visualizer module for creating charts and graphs
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os


class Visualizer:
    """Creates visualizations for student performance data"""

    def __init__(self, data: pd.DataFrame, output_dir: str = "reports"):
        """
        Initialize Visualizer

        Args:
            data (pd.DataFrame): Student performance data
            output_dir (str): Directory to save visualizations
        """
        self.data = data
        self.output_dir = output_dir
        sns.set_style("whitegrid")

        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def plot_score_distribution(self, save: bool = True) -> str:
        """
        Create histogram of score distribution

        Args:
            save (bool): Whether to save the plot

        Returns:
            str: Path to saved file or empty string
        """
        plt.figure(figsize=(10, 6))
        plt.hist(self.data["score"], bins=20, edgecolor="black", alpha=0.7)
        plt.xlabel("Score")
        plt.ylabel("Frequency")
        plt.title("Distribution of Student Scores")
        plt.grid(axis="y", alpha=0.75)

        if save:
            filepath = os.path.join(self.output_dir, "score_distribution.png")
            plt.savefig(filepath, dpi=300, bbox_inches="tight")
            plt.close()
            return filepath

        plt.show()
        return ""

    def plot_subject_performance(self, save: bool = True) -> str:
        """
        Create bar chart of average performance by subject

        Args:
            save (bool): Whether to save the plot

        Returns:
            str: Path to saved file or empty string
        """
        subject_avg = self.data.groupby("subject")["score"].mean().sort_values()

        plt.figure(figsize=(12, 6))
        subject_avg.plot(kind="barh", color="skyblue", edgecolor="black")
        plt.xlabel("Average Score")
        plt.ylabel("Subject")
        plt.title("Average Performance by Subject")
        plt.tight_layout()

        if save:
            filepath = os.path.join(self.output_dir, "subject_performance.png")
            plt.savefig(filepath, dpi=300, bbox_inches="tight")
            plt.close()
            return filepath

        plt.show()
        return ""

    def plot_top_students(self, top_n: int = 10, save: bool = True) -> str:
        """
        Create bar chart of top performing students

        Args:
            top_n (int): Number of top students to show
            save (bool): Whether to save the plot

        Returns:
            str: Path to saved file or empty string
        """
        student_avg = self.data.groupby("student_id")["score"].mean().nlargest(top_n)

        plt.figure(figsize=(12, 6))
        student_avg.plot(kind="barh", color="lightgreen", edgecolor="black")
        plt.xlabel("Average Score")
        plt.ylabel("Student ID")
        plt.title(f"Top {top_n} Performing Students")
        plt.tight_layout()

        if save:
            filepath = os.path.join(self.output_dir, "top_students.png")
            plt.savefig(filepath, dpi=300, bbox_inches="tight")
            plt.close()
            return filepath

        plt.show()
        return ""

    def plot_score_boxplot(self, save: bool = True) -> str:
        """
        Create boxplot of scores by subject

        Args:
            save (bool): Whether to save the plot

        Returns:
            str: Path to saved file or empty string
        """
        plt.figure(figsize=(12, 6))
        sns.boxplot(data=self.data, x="subject", y="score", hue="subject", palette="Set2", legend=False)
        plt.xticks(rotation=45, ha="right")
        plt.xlabel("Subject")
        plt.ylabel("Score")
        plt.title("Score Distribution by Subject")
        plt.tight_layout()

        if save:
            filepath = os.path.join(self.output_dir, "score_boxplot.png")
            plt.savefig(filepath, dpi=300, bbox_inches="tight")
            plt.close()
            return filepath

        plt.show()
        return ""

    def generate_all_plots(self) -> list:
        """
        Generate all visualization plots

        Returns:
            list: Paths to all saved plots
        """
        plots = []
        plots.append(self.plot_score_distribution(save=True))
        plots.append(self.plot_subject_performance(save=True))
        plots.append(self.plot_top_students(save=True))
        plots.append(self.plot_score_boxplot(save=True))
        return plots
