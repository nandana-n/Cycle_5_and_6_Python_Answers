import csv

data = {
    "Name": ["Anu", "Nandana", "Rahul"],
    "Age": [20, 21, 22],
    "Course": ["MCA", "MCA", "BCA"]
}

filename = "students_output.csv"

with open(filename, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=data.keys())
    writer.writeheader()

    for i in range(len(data["Name"])):
        row = {key: values[i] for key, values in data.items()}
        writer.writerow(row)

print("CSV file written successfully")

with open(filename, "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
