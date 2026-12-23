import os
import psycopg2


def load_data(clean_df):
    try:
        conn = psycopg2.connect(
            dbname=os.environ["DB_NAME"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            host=os.getenv("DB_HOST", "localhost"),
            port=os.getenv("DB_PORT", "5432"),
        )
        cur = conn.cursor()
        insert_query = """
		INSERT INTO matches
		(match_number, round_number, match_year, match_month, match_day, match_time,
		location, home_team, away_team, group_name, result)
		VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
		ON CONFLICT (match_number) DO UPDATE
		SET round_number = EXCLUDED.round_number,
			match_year = EXCLUDED.match_year,
			match_month = EXCLUDED.match_month,
			match_day = EXCLUDED.match_day,
			match_time = EXCLUDED.match_time,
			location = EXCLUDED.location,
			home_team = EXCLUDED.home_team,
			away_team = EXCLUDED.away_team,
			group_name = EXCLUDED.group_name,
			result = EXCLUDED.result;
		"""

        for _, row in clean_df.iterrows():
            cur.execute(
                insert_query,
                (
                    row["Match Number"],
                    row["Round Number"],
                    row["year"],
                    row["month"],
                    row["day"],
                    row["time"],
                    row["Location"],
                    row["Home Team"],
                    row["Away Team"],
                    row["Group"],
                    row["Result"],
                ),
            )

        match_numbers = [int(number) for number in clean_df["Match Number"]]
        cur.execute(
            "SELECT COUNT(*) FROM matches WHERE match_number = ANY(%s);",
            (match_numbers,),
        )

        count = cur.fetchone()[0]
        expected = len(match_numbers)

        if count != expected:
            raise ValueError(f"Expected {expected} records, found {count}")

        conn.commit()
        print(f"Data loaded successfully! {count} records verified.")
    except Exception:
        if "conn" in locals():
            conn.rollback()
        raise

    finally:
        if "cur" in locals():
            cur.close()
        if "conn" in locals():
            conn.close()
