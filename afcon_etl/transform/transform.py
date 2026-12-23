import pandas as pd

REQUIRED_COLUMNS = {
    "Match Number",
    "Round Number",
    "Date",
    "Location",
    "Home Team",
    "Away Team",
    "Group",
    "Result",
}


def transform_data(df):
    missing_columns = REQUIRED_COLUMNS - set(df.columns)

    if missing_columns:
        raise ValueError(f"Missing columns: {sorted(missing_columns)}")

    if df.empty:
        raise ValueError("Input dataset is empty")

    clean_df = df.copy()

    match_numbers = pd.to_numeric(
        clean_df["Match Number"], errors="raise"
    )

    if (
        match_numbers.isna().any()
        or (match_numbers <= 0).any()
        or (match_numbers % 1 != 0).any()
    ):
        raise ValueError("Invalid match numbers")

    clean_df["Match Number"] = match_numbers.astype(int)

    clean_df["Date"] = pd.to_datetime(
        clean_df["Date"],
        format="%d/%m/%Y %H:%M",
        errors="raise",
    )

    if clean_df["Date"].isna().any():
        raise ValueError("Missing match dates")

    for column in ["Home Team", "Away Team", "Location"]:
        clean_df[column] = clean_df[column].astype("string").str.strip()

        if clean_df[column].isna().any() or clean_df[column].eq("").any():
            raise ValueError(f"Missing values in {column}")

    clean_df = clean_df.drop_duplicates()

    if clean_df["Match Number"].duplicated().any():
        raise ValueError("Conflicting duplicate match numbers")

    clean_df["year"] = clean_df["Date"].dt.year
    clean_df["month"] = clean_df["Date"].dt.month
    clean_df["day"] = clean_df["Date"].dt.day
    clean_df["time"] = clean_df["Date"].dt.time

    clean_df = clean_df.drop(columns=["Date"])

    clean_df = clean_df.astype(object).where(
        pd.notna(clean_df), None
    )

    print("Data transformed and validated successfully!")

    return clean_df