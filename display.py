"""Display class: prints the menu and the results."""


class Display:
    """Handles all console output."""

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

    def show_rows(self, rows, columns, limit):
        # print the first rows as a simple table
        header = ""
        for col in columns:
            header += col[:12].ljust(14)
        print(header)
        for row in rows[:limit]:
            line = ""
            for col in columns:
                line += str(row[col])[:12].ljust(14)
            print(line)
        print(f"\nShowing {min(limit, len(rows))} of {len(rows)} rows.")