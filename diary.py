import os
import datetime

filename = "diary.txt"

try:
    # Check if diary.txt exists
    if not os.path.exists(filename):
        with open(filename, "w") as file:
            pass
        print("New diary file created.")

    # Ask the user for a diary entry
    entry = input("Enter your diary entry: ")

    # Get the current date and time
    timestamp = datetime.datetime.now()

    # Append the entry to diary.txt
    with open(filename, "a") as file:
        file.write(f"{timestamp}: {entry}\n")

    print("Diary entry saved successfully.")

    # Read and display all diary entries
    with open(filename, "r") as file:
        content = file.read()

    print("\n--- DIARY ENTRIES ---")
    print(content)

except OSError as error:
    print("An error occurred while working with the file:")
    print(error)
    