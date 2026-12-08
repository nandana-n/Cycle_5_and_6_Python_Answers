source = input("Enter source file name: ")
destination = input("Enter destination file name: ")

try:
    with open(source, "r") as file:
        lines = file.readlines()

    with open(destination, "w") as file:
        for i in range(0, len(lines), 2):
            file.write(lines[i])

    print("Odd lines copied successfully")
except FileNotFoundError:
    print("Source file not found")
