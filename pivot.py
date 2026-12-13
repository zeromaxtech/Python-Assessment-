"""pivot table using the databse and show available data to form pivot table ."""


class Pivot:
    
#intialize
    def __init__(self):
        self.result = {}

    def get_columns(self,rows):
        # Read the columns
        return list(rows[0].keys())

    def build(self, rows, group_col, value_col, by_month=False):
        """Sum value_col for each value in group_col."""
        self.result = {}
        for row in rows:
            key = str(row[group_col])
            if by_month:
                key = key[:7]  # keep only YYYY-MM
            try:
                value = float(row[value_col])
            except (ValueError, TypeError):
                continue  # skip rows with a bad number
            if key in self.result:
                self.result[key] += value
            else:
                self.result[key] = value
        return self.result

    def search(self, rows, column, text):
        """Return rows where column contains text (ignore case)."""
        found = []
        for row in rows:
            if text.lower() in str(row[column]).lower():
                found.append(row)
        return found
            



    def grand_total(self):
        # Calculate the grand total
        total = 0
        for key in self.result:
            total += self.result[key]
        return total




if __name__ == "__main__":
    from csv_loader import CsvLoader
    loader = CsvLoader()
    loader.load_csv("retail_sales_dataset.csv")
    p = Pivot()
    print(p.get_columns(loader.rows))
    print(p.build(loader.rows, "Product Category", "Total Amount"))
    print(p.grand_total())
    print(len(p.search(loader.rows, "Product Category", "Electronics")))


            
