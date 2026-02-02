import sqlite3
import logging
import pandas as pd

logging.basicConfig(
    level=logging.DEBUG,
    format='[Movies]:%(asctime)s:%(levelname)s:%(message)s'
)

user_id = "Shannon Bee"
permission = "Admin"

def mod_db():
    csv_path = "imdb_top_1000.csv"
    db_path = "imdb_top_1000.sqlite"
    table_name = "imdb_top_1000"

    # Read CSV
    df = pd.read_csv(csv_path)

    # (Optional but helpful) ensure Released_Year is numeric
    if "Released_Year" in df.columns:
        df["Released_Year"] = pd.to_numeric(df["Released_Year"], errors="coerce")

    with sqlite3.connect(db_path) as con:
        # Create/replace table
        df.to_sql(table_name, con, if_exists="replace", index=False)

        cur = con.cursor()

        # Verify table exists / row count
        cur.execute(f'SELECT COUNT(*) FROM "{table_name}"')
        print("Rows:", cur.fetchone()[0])

        # Update year for a specific title (parameterized)
        cur.execute(
            f'UPDATE "{table_name}" SET Released_Year = ? WHERE Series_Title = ?',
            (1995, "Pulp Fiction")
        )

        # Delete a record/row (use Series_Title, not name)
        cur.execute(
            f'DELETE FROM "{table_name}" WHERE Series_Title = ?',
            ("Star Wars",)
        )
        # NOTE: the title in this dataset may be longer than "Star Wars".
        # If delete deletes 0 rows, print titles that contain Star Wars:
        # cur.execute(f'SELECT Series_Title FROM "{table_name}" WHERE Series_Title LIKE ?', ("%Star Wars%",))

        print("Database manipulation from Kaggle database imdb_top_1000")

        while True:
            mov_year = input("What movie year are you looking for?: ").strip()

            # Query by Released_Year (not "year")
            cur.execute(
                f'SELECT Series_Title, Released_Year, Genre FROM "{table_name}" WHERE Released_Year = ?',
                (mov_year,)
            )
            year_ans = cur.fetchall()

            if year_ans:
                for row in year_ans:
                    print(*row)
            else:
                print(f"Sorry, there are no movies in here from {mov_year}")

            logging.debug("User ID: %s, Permission Level: %s", user_id, permission)

            all_done = input("Do you want to look up another year? (y/n): ").strip().lower()
            if all_done != "y":
                break

        print("Thanks for stopping by!")
        # exiting the `with` commits automatically if no exception

def main():
    mod_db()

if __name__ == "__main__":
    main()
