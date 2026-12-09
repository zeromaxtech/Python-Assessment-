"""Loads a CSV file into a list of dictionaries."""
import csv
import os


class CsvLoader:
    """Reads a CSV file and keeps its rows."""

    def __init__(self):
        self.file_path = ""
        self.rows = []

    def load_csv(self, path):
        """Load the file. Return True if it worked."""
        if not self.verify_path(path):
            print("File not found.")
            return False
        self.file_path = path
        self.clear_data()
        try:
            with open(self.file_path, mode="r", newline="") as f:
                for row in csv.DictReader(f):
                    self.rows.append(row)
            return True
        except (OSError, csv.Error, UnicodeDecodeError):
            print("Could not read the file.")
            self.clear_data()
            return False
        finally:
            print("Rows loaded:", self.get_row_count())

    def get_row_count(self):
        """Return how many rows are loaded."""
        return len(self.rows)

    def verify_path(self, path):
        """Return True if the file exists."""
        return os.path.isfile(path)

    def clear_data(self):
        """Remove old rows so reloading does not double them."""
        self.rows = []


if __name__ == "__main__":
    loader = CsvLoader()
    loader.load_csv("retail_sales_dataset.csv")
    print("Row count:", loader.get_row_count())
    print("First row:", loader.rows[0] if loader.rows else "No data")
    loader.load_csv("wrong.csv")