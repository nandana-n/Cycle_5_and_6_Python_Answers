filename = input("Enter file name: ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()
    print("List of lines:", lines)
except FileNotFoundError:
    print("File not found")
