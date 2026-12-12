# Retail Sales CLI

## Quick start

```
git clone https://github.com/zeromaxtech/Python-Assessment-.git
cd Python-Assessment-
py main.py
```

On Mac or Linux, use `python3 main.py` instead of `py main.py`.
You need Python 3.10 or newer. There is nothing to install.

## About this project

This is my Python project for the Gisma programming module. It is a small
command-line program for a shop's sales data. You load a CSV file, and then
you can see total sales by category or by month, search for a word in any
column, or print the first rows. I used only Python's built-in modules
(`csv`, `os` and `re`).

## Purpose

I chose a small retail shop because sales data is easy to understand. A shop
owner often has a CSV file but no quick way to see the totals. With this
program the owner can see them without opening Excel. The program takes the
column names from the file itself.

## Installation

- Python 3.10 or newer
- No packages to install
- Keep all `.py` files and `retail_sales_dataset.csv` in the same folder

## Example usage

```
--- Retail Sales System ---
1. Load CSV file
2. Pivot table
3. Search
4. Display rows
5. Exit
Enter your choice: 1
Enter the CSV file name to load: retail_sales_dataset.csv
Rows loaded: 1000

Enter your choice: 2
1 Transaction ID
2 Date
...
9 Total Amount
Group by column : 6
Sum column : 9

Product Category    Sum of Total Amount
Beauty              143515.00
Clothing            155580.00
Electronics         156905.00
TOTAL               456000.00
```

If you pick a date column (for example `2`), the program also asks
"group by month (y/n)?".

## Key features

- Loads a CSV file and checks the file name and path first
- Pivot table: sums any number column for any other column, or by month for dates
- Search in a chosen column (capital letters do not matter)
- Shows the first rows as a simple table
- Checks user input with regular expressions
- Handles missing or unreadable files without crashing

## Files

| File | Class | What it does |
|---|---|---|
| `main.py` | `System` | Runs the menu loop and connects the other classes |
| `csv_loader.py` | `CsvLoader` | Reads the CSV file into a list of dictionaries |
| `pivot.py` | `Pivot` | Groups and sums values, searches rows |
| `checker.py` | `Checker` | Checks formats with `re` and cleans text |
| `display.py` | `Display` | Prints the menu, tables and messages |
| `retail_sales_dataset.csv` | | Sample data, 1000 sales rows |

## Limitations

- All rows are kept in memory
- A pivot uses one group column and one sum column
- Month grouping expects dates written as `YYYY-MM-DD`
- Results can not be exported

