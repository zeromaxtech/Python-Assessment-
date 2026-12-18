"""Display class: prints the menu and the results."""


class Display:
    """Handles all console output."""
    
    def __init__(self):
        self.offset = 0

    def reset_offset(self):
        self.offset = 0

    def show_menu(self):
        # print the main menu
        print("\n--- Retail Sales System ---")
        print("1. Load CSV file")
        print("2. Pivot table")
        print("3. Search")
        print("4. Display rows")
        print("5. Exit")

    def show_message(self, text):
        # print one message line
        print(text)

    def show_columns(self, columns):
        # print the column names with numbers
        for i, name in enumerate(columns, start=1):
            print(i, name)

    def show_pivot(self, result, group_col, value_col, total):
        # print the pivot table
        print(f"\n{group_col:<20}Sum of {value_col}")
        for key in sorted(result):
            print(f"{key:<20}{result[key]:.2f}")
        print(f"{'TOTAL':<20}{total:.2f}")

    def show_rows(self, rows, columns, page_size=None, reset=False):
        if reset:
            self.offset = 0

        total = len(rows)
        if total == 0:
            print("No rows to display.")
            return

        step = page_size or self.PAGE_SIZE

        if self.offset >= total:
            self.offset = 0

        start = self.offset
        end = min(start + step, total)
        batch = rows[start:end]

        header = " | ".join(f"{col[:15]:<15}" for col in columns)
        print(f"\n{header}")
        print("-" * len(header))

        for row in batch:
            line = " | ".join(f"{str(row.get(col, ''))[:15]:<15}" for col in columns)
            print(line)

        print(f"Showing {start + 1}-{end} of {total} rows.")
        self.offset = end if end < total else 0
