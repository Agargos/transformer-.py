# File Read & Write Challenge + Error Handling Lab

try:
    # Ask the user for the filename
    filename = input("Enter the file name: ")

    # Open and read the file
    with open(filename, "r") as file:
        content = file.read()

    # Modify the content (example: make everything uppercase)
    modified_content = content.upper()

    # Write the modified content to a new file
    new_filename = "modified_" + filename
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"✅ File has been read and modified version saved as {new_filename}")

except FileNotFoundError:
    print("❌ Error: The file you entered does not exist.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
