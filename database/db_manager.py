
import sqlite3
import pandas as pd
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    BASE_DIR / "data" / "processed"
    / "indian_movies_cleaned.csv"
)

DATABASE_DIR = BASE_DIR / "database"
DATABASE_FILE = DATABASE_DIR / "bharatcinema.db"


def create_database():

    print("\n===================================")
    print("       BHARATCINEMA DNA")
    print("       DATABASE ENGINE")
    print("===================================\n")

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found: {DATA_FILE}"
        )

    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    # Load cleaned movie data
    df = pd.read_csv(DATA_FILE)

    # Connect to SQLite
    connection = sqlite3.connect(DATABASE_FILE)

    try:
        # Store movie records
        df.to_sql(
            "movies",
            connection,
            if_exists="replace",
            index=False
        )

        # Create useful indexes
        cursor = connection.cursor()

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_movie_name
            ON movies(Name)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_movie_year
            ON movies(Year)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_movie_director
            ON movies(Director)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_movie_genre
            ON movies(Primary_Genre)
        """)

        connection.commit()

        # Verify database
        cursor.execute("SELECT COUNT(*) FROM movies")
        total_movies = cursor.fetchone()[0]

        cursor.execute("PRAGMA table_info(movies)")
        columns = [row[1] for row in cursor.fetchall()]

        print("DATABASE CREATED SUCCESSFULLY!")
        print("-----------------------------------")
        print("Total movie records:", total_movies)
        print("Total columns:", len(columns))
        print("Database location:", DATABASE_FILE)

        print("\nDatabase columns:")
        for column in columns:
            print("-", column)

    finally:
        connection.close()


if __name__ == "__main__":
    create_database()
