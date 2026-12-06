
import pandas as pd
import os
import re

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_FILE = os.path.join(
    BASE_DIR, "data", "raw", "IMDb Movies India.csv"
)

PROCESSED_DIR = os.path.join(
    BASE_DIR, "data", "processed"
)

OUTPUT_FILE = os.path.join(
    PROCESSED_DIR, "indian_movies_cleaned.csv"
)


def clean_year(value):
    if pd.isna(value):
        return None

    match = re.search(r"\d{4}", str(value))
    return int(match.group()) if match else None


def clean_duration(value):
    if pd.isna(value):
        return None

    match = re.search(r"\d+", str(value))
    return int(match.group()) if match else None


def clean_data():
    print("\n===================================")
    print("      BHARATCINEMA DNA")
    print("      DATA CLEANING ENGINE")
    print("===================================\n")

    if not os.path.exists(RAW_FILE):
        raise FileNotFoundError(
            f"Dataset not found: {RAW_FILE}"
        )

    os.makedirs(PROCESSED_DIR, exist_ok=True)

    df = pd.read_csv(RAW_FILE, encoding="latin-1")

    print("Original records:", len(df))
    print("Original columns:", list(df.columns))

    # Standardize column names
    df.columns = df.columns.str.strip()

    # Clean text fields
    text_columns = [
        "Name", "Genre", "Director",
        "Actor 1", "Actor 2", "Actor 3"
    ]

    for column in text_columns:
        if column in df.columns:
            df[column] = (
                df[column]
                .astype("string")
                .str.strip()
                .replace("", pd.NA)
            )

    # Convert numeric fields
    if "Year" in df.columns:
        df["Year"] = df["Year"].apply(clean_year)

    if "Duration" in df.columns:
        df["Duration"] = df["Duration"].apply(clean_duration)

    if "Rating" in df.columns:
        df["Rating"] = pd.to_numeric(
            df["Rating"], errors="coerce"
        )

    if "Votes" in df.columns:
        df["Votes"] = pd.to_numeric(
            df["Votes"].astype(str).str.replace(",", "", regex=False),
            errors="coerce"
        )

    # Remove invalid records
    df = df.dropna(subset=["Name"])
    df = df.drop_duplicates(
        subset=["Name", "Year", "Director"]
    )

    # Add useful analytical features
    if "Year" in df.columns:
        df["Decade"] = (
            (df["Year"] // 10) * 10
        ).astype("Int64")

    if "Genre" in df.columns:
        df["Primary_Genre"] = (
            df["Genre"]
            .str.split(",")
            .str[0]
            .str.strip()
        )

    # Save cleaned dataset
    df.to_csv(OUTPUT_FILE, index=False)

    print("\n========== CLEANING REPORT ==========")
    print("Cleaned records:", len(df))
    print("Removed records:", "See original and cleaned counts")
    print("Missing values:\n", df.isnull().sum())
    print("\nOutput saved to:", OUTPUT_FILE)
    print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    clean_data()
