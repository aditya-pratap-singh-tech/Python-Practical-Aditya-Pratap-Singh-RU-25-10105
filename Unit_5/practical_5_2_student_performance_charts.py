# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 5
# Question Number: 5.2

"""Multi-Chart Student Performance Report using Pandas and Matplotlib."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "student_scores.csv"
BAR_CHART_PATH = BASE_DIR / "subject_averages_bar.png"
PIE_CHART_PATH = BASE_DIR / "grade_distribution_pie.png"
HIST_CHART_PATH = BASE_DIR / "percentage_histogram.png"

SUBJECTS = ["Python", "DBMS", "Data_Structures", "Mathematics", "Communication"]


def assign_grade(percentage: float) -> str:
    """Map overall percentage to letter grade A/B/C/D/F."""
    if percentage >= 85.0:
        return "A"
    if percentage >= 70.0:
        return "B"
    if percentage >= 55.0:
        return "C"
    if percentage >= 40.0:
        return "D"
    return "F"


def build_student_dataframe() -> pd.DataFrame:
    """Generate a reproducible dataset of 25 students across 5 subjects."""
    rng = np.random.default_rng(seed=105)
    names = [
        "Aarav", "Bhavna", "Chirag", "Diya", "Eshan",
        "Falguni", "Gaurav", "Harshita", "Ishaan", "Jhanvi",
        "Karan", "Lavanya", "Manav", "Nandini", "Omkar",
        "Pallavi", "Qasim", "Riya", "Siddharth", "Tanvi",
        "Uday", "Vaishnavi", "Wasim", "Yash", "Zoya",
    ]
    base_ability = rng.normal(loc=70.0, scale=14.0, size=len(names))
    data: dict[str, object] = {
        "Roll_No": [f"RU-25-{10101 + idx}" for idx in range(len(names))],
        "Name": names,
    }
    for subject in SUBJECTS:
        scores = np.clip(
            np.round(base_ability + rng.normal(0.0, 8.0, size=len(names)), 1),
            22.0,
            99.0,
        )
        data[subject] = scores

    df = pd.DataFrame(data)
    df["Total_Score"] = df[SUBJECTS].sum(axis=1).round(1)
    df["Percentage"] = (df["Total_Score"] / (len(SUBJECTS) * 100.0) * 100.0).round(2)
    df["Grade"] = df["Percentage"].apply(assign_grade)
    return df


def save_subject_bar_chart(df: pd.DataFrame, output_path: Path) -> None:
    """Generate a grouped bar chart comparing overall vs passing-group subject averages."""
    overall_means = df[SUBJECTS].mean()
    passing_df = df[df["Percentage"] >= 55.0]
    passing_means = passing_df[SUBJECTS].mean()

    x = np.arange(len(SUBJECTS))
    width = 0.36

    fig, ax = plt.subplots(figsize=(10, 6))
    bars_all = ax.bar(
        x - width / 2,
        overall_means.values,
        width,
        label="All Students Avg",
        color="#2563eb",
        edgecolor="#1e3a8a",
    )
    bars_pass = ax.bar(
        x + width / 2,
        passing_means.values,
        width,
        label="Grade C+ (>=55%) Avg",
        color="#10b981",
        edgecolor="#065f46",
    )

    for bar_group in (bars_all, bars_pass):
        for bar in bar_group:
            height = bar.get_height()
            ax.annotate(
                f"{height:.1f}",
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 4),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=9,
                fontweight="bold",
            )

    ax.set_title("Subject-Wise Average Marks Comparison (N = 25)", fontsize=14, fontweight="bold", pad=14)
    ax.set_xlabel("Subjects", fontsize=11)
    ax.set_ylabel("Average Marks (out of 100)", fontsize=11)
    ax.set_xticks(x)
    ax.set_xticklabels([s.replace("_", " ") for s in SUBJECTS])
    ax.set_ylim(0, 105)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend(loc="upper right")
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def save_grade_pie_chart(df: pd.DataFrame, output_path: Path) -> None:
    """Generate a percentage grade distribution pie chart with exploded largest slice."""
    grade_order = ["A", "B", "C", "D", "F"]
    grade_colors = {
        "A": "#22c55e",
        "B": "#3b82f6",
        "C": "#f59e0b",
        "D": "#ef4444",
        "F": "#6b7280",
    }
    counts = df["Grade"].value_counts().reindex(grade_order, fill_value=0)
    non_zero = counts[counts > 0]

    max_idx = int(np.argmax(non_zero.values))
    explode = [0.09 if idx == max_idx else 0.0 for idx in range(len(non_zero))]
    colors = [grade_colors[grade] for grade in non_zero.index]

    fig, ax = plt.subplots(figsize=(9, 6))
    wedges, _, _ = ax.pie(
        non_zero.values,
        labels=None,
        autopct="%1.1f%%",
        pctdistance=0.72,
        startangle=130,
        explode=explode,
        colors=colors,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5},
        textprops={"fontsize": 10, "fontweight": "bold", "color": "#0f172a"},
    )
    ax.set_title("Student Grade Distribution (%)", fontsize=14, fontweight="bold", pad=16)
    ax.legend(
        wedges,
        [f"Grade {g} ({c} students)" for g, c in zip(non_zero.index, non_zero.values)],
        title="Grade Breakdown",
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
    )
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def save_percentage_histogram(df: pd.DataFrame, output_path: Path) -> None:
    """Generate a styled histogram showing the distribution of overall percentages."""
    mean_pct = float(df["Percentage"].mean())

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.hist(
        df["Percentage"],
        bins=8,
        color="#8b5cf6",
        edgecolor="#4c1d95",
        alpha=0.85,
        label="Student Count",
    )
    ax.axvline(
        mean_pct,
        color="#dc2626",
        linestyle="--",
        linewidth=2,
        label=f"Class Mean ({mean_pct:.2f}%)",
    )
    ax.set_title("Distribution of Overall Student Percentages", fontsize=14, fontweight="bold", pad=14)
    ax.set_xlabel("Overall Percentage (%)", fontsize=11)
    ax.set_ylabel("Number of Students", fontsize=11)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def main() -> None:
    """Compute student performance metrics and export 3 high-DPI charts."""
    df = build_student_dataframe()
    df.to_csv(CSV_PATH, index=False)

    subject_averages = df[SUBJECTS].mean().round(2)
    grade_counts = df["Grade"].value_counts().sort_index()

    save_subject_bar_chart(df, BAR_CHART_PATH)
    save_grade_pie_chart(df, PIE_CHART_PATH)
    save_percentage_histogram(df, HIST_CHART_PATH)

    print("=== Multi-Chart Student Performance Report ===")
    print(f"Total Students   : {len(df)}")
    print(f"Dataset Saved    : {CSV_PATH.name}")
    print("\nSubject Averages:")
    for subject, avg in subject_averages.items():
        print(f"  - {subject:<16}: {avg:.2f}")
    print("\nGrade Distribution:")
    for grade, count in grade_counts.items():
        print(f"  - Grade {grade}: {count}")
    print(
        f"\nSaved Charts (300 DPI): {BAR_CHART_PATH.name}, "
        f"{PIE_CHART_PATH.name}, {HIST_CHART_PATH.name}"
    )


if __name__ == "__main__":
    main()
