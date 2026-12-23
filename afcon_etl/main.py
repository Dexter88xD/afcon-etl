import sys

from extract.extract import extract_data
from transform.transform import transform_data
from load.load import load_data


def main():
    try:
        df = extract_data()
        clean_df = transform_data(df)
        load_data(clean_df)
        return 0

    except Exception as e:
        print(f"ETL pipeline failed: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
