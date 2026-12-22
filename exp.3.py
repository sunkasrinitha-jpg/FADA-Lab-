import pandas as pd
from pathlib import Path

BASE_DIR = Path.cwd()
DATA_FILE = BASE_DIR / "student_performance.csv"


def create_dataset():
    if not DATA_FILE.exists():

        data = {
            "Student": [
                "Asha", "Bharat", "Charan", "Divya", "Esha",
                "Farhan", "Gita", "Hari", "Isha", "Jay"
            ],
            "Study_Hours": [2, 3, 4, 5, 6, 7, 8, 2, 9, 5],
            "Marks": [45, 50, 55, 65, 68, 72, 80, 42, 90, 60]
        }

        df = pd.DataFrame(data)

        df["Result"] = df["Marks"].apply(
            lambda mark: "Pass" if mark >= 40 else "Fail"
        )

        df.to_csv(DATA_FILE, index=False)


def main():

    create_dataset()

    df = pd.read_csv(DATA_FILE)

    print("=" * 50)
    print("STUDENT PERFORMANCE ANALYSIS")
    print("PREPARED BY: S. SRINITHA")
    print("=" * 50)

    print("\nSTUDENT PERFORMANCE DATASET")
    print(df)

    # Descriptive statistics
    for column in ["Study_Hours", "Marks"]:

        print("\nSTATISTICS FOR", column)

        print("Mean:", df[column].mean())
        print("Median:", df[column].median())
        print("Mode:", df[column].mode().tolist())
        print("Variance:", df[column].var())
        print("Standard Deviation:", df[column].std())

    # Simple probability
    total_students = len(df)

    pass_count = (df["Result"] == "Pass").sum()

    probability_pass = pass_count / total_students

    # Conditional probability
    above_threshold = df[df["Study_Hours"] > 4]

    pass_above_threshold = (
        above_threshold["Result"] == "Pass"
    ).sum()

    if len(above_threshold) > 0:
        conditional_probability = (
            pass_above_threshold / len(above_threshold)
        )
    else:
        conditional_probability = 0

    print("\nPROBABILITY")

    print("Total students:", total_students)
    print("Students passed:", pass_count)

    print(
        "Probability of passing:",
        format(probability_pass, ".2f")
    )

    print(
        "Students studying more than 4 hours:",
        len(above_threshold)
    )

    print("Passed among them:", pass_above_threshold)

    print(
        "P(Pass | Study Hours > 4):",
        format(conditional_probability, ".2f")
    )

    # Correlation
    correlation = df["Study_Hours"].corr(df["Marks"])

    print(
        "\nCorrelation between study hours and marks:",
        format(correlation, ".3f")
    )

    print("\n" + "=" * 50)
    print("REPORT PREPARED BY: S. SRINITHA")
    print("=" * 50)


main()