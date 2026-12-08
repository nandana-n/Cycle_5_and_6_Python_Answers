import csv

filename = input("Enter CSV file name (default students.csv): ")
if filename == "":
    filename = "students.csv"

try:
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        columns = reader.fieldnames

    print("Available columns:", columns)
    column = input("Enter column name to display: ")

    if columns and column in columns:
        for row in rows:
            print(row[column])
    else:
        print("Column not found")
except FileNotFoundError:
    print("CSV file not found")
