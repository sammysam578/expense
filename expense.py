#Expense Tracker simple project for adding, viewing, and deleting the expense
import csv
import os

while True:
    print("1. You want to add your expense")
    print("2. You want to view your Expenses")
    print("3. You want to calculate total Expenses")
    print("4. You want to Delete your Expense")
    print("5. Exit")

    choice = input("Please what you want to choose: ")

    # Add expense
    if choice == "1":

        amount = input("Enter your amount: ")
        category = input("Enter what category is the expense: ")
        date = input("Enter date of this expense: ")
        note = input("Enter note you want to add for this expense: ")

        try:
            if float(amount) <= 0:
                print("Less amount is not applicable")
                continue

            with open("expenses.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([amount, category, date, note])

            print("Your expense is added successfully")

        except ValueError:
            print("Please enter a valid amount!")

    # View expenses
    elif choice == "2":

        if os.path.exists("expenses.csv"):

            with open("expenses.csv", "r") as file:
                reader = csv.reader(file)

                for row in reader:
                    print(row)

        else:
            print("You have no expense")

    # Total expenses
    elif choice == "3":

        total = 0

        if os.path.exists("expenses.csv"):

            with open("expenses.csv", "r") as file:
                reader = csv.reader(file)

                for row in reader:
                    total = total + float(row[0])

            print("You total expense:", total)

        else:
            print("You have no expense")

    # Delete expense
    elif choice == "4":

        if os.path.exists("expenses.csv"):

            expenses = []

            with open("expenses.csv", "r") as file:
                reader = csv.reader(file)

                for row in reader:
                    expenses.append(row)

            for i in range(len(expenses)):
                print(i + 1, expenses[i])

            try:
                number = int(input("Expense you want to delete: "))

                if number >= 1 and number <= len(expenses):

                    expenses.pop(number - 1)

                    with open("expenses.csv", "w", newline="") as file:
                        writer = csv.writer(file)
                        writer.writerows(expenses)

                    print("Your expense is deleted!")

                else:
                    print("Its not valid")

            except ValueError:
                print("Enter a number")

        else:
            print("No expense found")

    # Exit
    elif choice == "5":

        print("Thank you!")
        break

    else:
        print("Wrong")
