<<<<<<< HEAD
# this is main project file

def main():
    print("this is main project func")

if __name__ == "__main__":
    main() # this is what will be executed when the script is run directly
=======
from csv_loader import CsvLoader
from pivot import Pivot
from checker import Checker

LIMIT = 10  # how many rows to show

class System:
    #rmanagemnt system 

    def __init__(self):
        self.loader = CsvLoader()
        self.pivot = Pivot()
        self.checker = Checker()
        self.display = Display()

    def get_columns(self):
        #return the columns 
        return self.pivot.get_columns(self.loader.rows)

    def pick_column(self,prompt):
        #ask the column 
        columns = self.get_columns()
        self.display.show_columns(columns)
        while True:
            try :
                choice = int(input(prompt))
                if 1<= choice <= len(columns):
                    return columns[choice -1 ]
                self.display.show_message("number out of range. Try again")
                expect ValueError:
                self.display.show_message("Please enter a new number")

    def do_load(self):
        #ask to file name to load
        file_name = input("Enter the CSV file name to load: ")
        if self.loader.load_csv(file_name):
            self.loader.load_csv(file_name)
        else:
            self.display.show_message("name must end with .csv")

    def do_pivot(self):
        #ask for columns 
        group_col = self.pick_column("Group by column : ")
        value_col = self.pick_column("Sum column : ")
        by_month = False
        first_value = str(self.loader.rows[0][group_col])
        if self.checker.is_date(first_value):
            answer =  input("group by month (y/n) ? ").lower()
            by_month = answer == "y"
        result = self.pivot.build_pivot(self.loader.rows,group_col,value_col,by_month)
        self.display.show_pivot(result,group_col,value_col,self.pivot.total)

    def do_search(self):
        #search for data
        column = self.pick_column("Search in column : ")
        text = self.checker.clean_text(input("Search for text : "))
        if not self.checker.is_clean_text(text):
            self.display.show_message("Invalid search text.")
            return
        found= self.pivot.search(self.loader.rows,column,text)
        if len(found) == 0:
            self.display.show_message("No matches found.")
        else:
            self.display.show_rows(found,self.get_columns(),10)

    def run(self):
        # the main loop
        while True:
            self.display.show_menu()
            choice = input("Enter your choice: ").strip()
            if choice == "1":
                name = input("Enter the CSV file name to load: ")
                if self.checker.is_csv_name(name):
                    self.loader.load_csv(name)
                else:
                    self.display.show_message("Name must end with .csv")
            elif choice == "2":
                self.do_pivot() 
            elif choice == "3":
                self.do_search()
            elif choice == "4":
                self.display.show_rows(self.loader.rows,self.get_columns(),10)
            elif choice == "5":
                self.display.show_message("Goodbye.")
                break

    def main():
        #main function to run the system
        system = System()
        system.run()

if __name__ == "__main__":
    main()



    
>>>>>>> e8e91a1 (Add complete 5-file Python CLI management system)
