# 9. Mini Notepad

# Create menu:

# 1. Write File
# 2. Append File
# 3. Read File
# 4. Exit

# Use proper file modes for each option.

while True:
    print("\n===== MINI NOTEPAD =====")
    print("1. Write File")
    print("2. Append File")
    print("3. Read File")
    print("4. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            with open("notepad.txt", "w") as f:
                data = input("Enter text: ")
                f.write(data + "\n")
                print("File written successfully!")

        elif choice == "2":
            with open("notepad.txt", "a") as f:
                data = input("Enter text: ")
                f.write(data + "\n")
                print("Data appended successfully!")

        elif choice == "3":
            with open("notepad.txt", "r") as f:
                data = f.read()
                print("\n===== FILE CONTENTS =====")
                print(data)

        elif choice == "4":
            print("Exiting Mini Notepad...")
            break

        else:
            print("Invalid choice! Please try again.")

    except FileNotFoundError:
        print("File does not exist. Please write something first.")

    except OSError as e:
        print("Error:", e)
