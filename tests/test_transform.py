import unittest
from datetime import time
import pandas as pd
from afcon_etl.transform.transform import transform_data


class TestTransformData(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame(
            [
                {
                    "Match Number": 1,
                    "Round Number": "1",
                    "Date": "21/12/2025 20:00",
                    "Location": "Stade Prince Moulay Abdellah",
                    "Home Team": "Morocco",
                    "Away Team": "Comoros",
                    "Group": "Group A",
                    "Result": "2 - 0",
                }
            ]
        )

    def test_valid_transformation(self):
        result = transform_data(self.df)

        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0]["year"], 2025)
        self.assertEqual(result.iloc[0]["month"], 12)
        self.assertEqual(result.iloc[0]["day"], 21)
        self.assertEqual(result.iloc[0]["time"], time(20, 0))
        self.assertNotIn("Date", result.columns)

    def test_input_is_not_modified(self):
        original = self.df.copy(deep=True)

        transform_data(self.df)

        pd.testing.assert_frame_equal(self.df, original)

    def test_missing_column(self):
        df = self.df.drop(columns=["Date"])

        with self.assertRaises(ValueError):
            transform_data(df)

    def test_empty_dataset(self):
        with self.assertRaises(ValueError):
            transform_data(self.df.iloc[0:0])

    def test_invalid_date(self):
        self.df.loc[0, "Date"] = "invalid-date"

        with self.assertRaises(ValueError):
            transform_data(self.df)

    def test_missing_date(self):
        self.df.loc[0, "Date"] = None

        with self.assertRaises(ValueError):
            transform_data(self.df)

    def test_invalid_match_number(self):
        self.df.loc[0, "Match Number"] = -1

        with self.assertRaises(ValueError):
            transform_data(self.df)

    def test_missing_home_team(self):
        self.df.loc[0, "Home Team"] = ""

        with self.assertRaises(ValueError):
            transform_data(self.df)

    def test_identical_duplicate_rows(self):
        df = pd.concat([self.df, self.df], ignore_index=True)

        result = transform_data(df)

        self.assertEqual(len(result), 1)

    def test_conflicting_match_numbers(self):
        duplicate = self.df.copy()
        duplicate.loc[0, "Home Team"] = "Senegal"

        df = pd.concat([self.df, duplicate], ignore_index=True)

        with self.assertRaises(ValueError):
            transform_data(df)

    def test_missing_knockout_group_is_allowed(self):
        self.df.loc[0, "Group"] = None
        self.df.loc[0, "Round Number"] = "Quarter Finals"

        result = transform_data(self.df)

        self.assertIsNone(result.iloc[0]["Group"])


if __name__ == "__main__":
    unittest.main()
