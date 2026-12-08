import csv

filename = input("Enter CSV file name (default sample_rows.csv): ")
if filename == "":
    filename = "sample_rows.csv"

try:
    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
except FileNotFoundError:
    print("CSV file not found")
