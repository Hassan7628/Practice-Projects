import csv, os

# Save csv file in the current working directory
project_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(project_dir)

# List to store separate dictionaries for each expense entry
expenses = []

def add_expense():
    while True:
        print()
        expense = input("Enter the expense: ")

        # Check if amount is integer or float, if not give an error
        try:
            amount = float(input("Enter the expense amount: "))
        except ValueError:
            print("\nPlease Enter a valid value\n")
            continue

        # Add the expense as a separate dictionary entry in the list
        expenses.append({"Expense": expense, "Amount": amount})

        print(f"\n{expense} added!")

        print()
        option = input("Do you wish to add more (yes/no): ")

        if option.lower() == "yes":
            continue
        elif option.lower() == "no":
            csv_add()
            print("\nExiting the program")
            break
        else:
            print("\nInvalid Option")
            break
    return

def csv_add():
    with open("expense.csv", "a+", newline="") as file:
        # Move to the beginning of the file to read the header
        file.seek(0)

        header = file.readline().strip()
        writer = csv.DictWriter(file, fieldnames=["Expense", "Amount"])

        if not header:
            writer.writeheader()  # Write headers if file is empty

        # Write each expense entry as a separate row in the CSV
        writer.writerows(expenses)

if __name__ == "__main__":
    add_expense()
