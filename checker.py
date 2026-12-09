import re



class Checker:

    def __init__(self):
        self.DATE_PATTERN = r"^\d{4}-\d{2}-\d{2}$"     # 2023-11-24
        self.NUMBER_PATTERN = r"^-?\d+(\.\d+)?$"       # 12, -5 or 12.5
        self.FILE_PATTERN = r"^[\w\-. /\\:]+\.csv$"    # sales.csv or data/sales.csv
        self.TEXT_PATTERN = r"^[\w\s\-.]+$"            # letters, digits, space, - .
        self.EMPTY_PATTERN = r"^\s*$"                  # nothing or only spaces

    def is_empty(self,text):
        #true if emplty or only spaces
        return re.match(self.EMPTY_PATTERN, text) is not None

    def is_date(self, text):
        #true if text is in the format YYYY-MM-DD
        return re.match(self.DATE_PATTERN, text) is not None

    def is_number(self, text):
        #true if text is a number (integer or float)
        return re.match(self.NUMBER_PATTERN, text) is not None

    def is_csv_name(self, text):
        #true if text is a valid csv file name
        return re.match(self.FILE_PATTERN, text) is not None

    def is_clean_text(self, text):
        #true if text contains only letters, digits, spaces, - and .
        if self.is_empty(text):
            return False
        return re.match(self.TEXT_PATTERN, text) is not None

    def clean_text(self, text):
        #remove all characters that are not letters, digits, spaces, - or .
        return re.sub(r"[^\w\s\-.]", "", text)

    def count_bad(self,rows,columns,kind):
        # to check data 
        bad = 0
        for row in rows:
            value  = str(row[columns])
            if kind == "date" and not self.is_date(value):
                bad += 1
            elif kind == "number" and not self.is_number(value):
                bad += 1
            return bad

if __name__ == "__main__":
    c = Checker()
    print(c.is_date("2023-11-24"), c.is_date("24-11-2023"))
    print(c.is_number("12.5"), c.is_number("abc"))
    print(c.is_csv_name("retail_sales_dataset.csv"),
          c.is_csv_name("retail_sales_dataset"))
    print(c.is_clean_text("Beauty"), c.is_clean_text("@@@"))
    print(c.is_empty("   "), c.is_empty("a"))
    print(repr(c.clean_text("  Beauty    care  ")))
    from csv_loader import CsvLoader
    loader = CsvLoader()
    loader.load_csv("retail_sales_dataset.csv")
    print(c.count_bad(loader.rows, "Date", "date"))
    print(c.count_bad(loader.rows, "Total Amount", "number"))
    print(c.count_bad(loader.rows, "Gender", "number"))