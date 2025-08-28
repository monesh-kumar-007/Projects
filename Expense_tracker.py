import csv
from datetime import datetime

def add_expense():
    amount=input("Enter amount: ₹")
    category=input("Enter category (e.g., Food, Travel, Bills): ")
    note=input("Enter a short note (optional): ")
    date=datetime.now().strftime("%Y-%m-%d")

    with open("expenses.csv", "a", newline='') as file:
        writer=csv.writer(file)
        writer.writerow([date, amount, category, note])
    
    print(" Expense added successfully!")

def view_expenses():
    try:
        file = open("expenses.csv", "r")
        print("\nAll Expenses:")
        print("Date        Amount     Category        Note")
        print("-" * 50)

        for line in file:
            row = line.strip().split(",")
            print(f"{row[0]}   ₹{row[1]}     {row[2]}        {row[3]}")

        file.close()
    except FileNotFoundError:
        print("No expenses recorded yet.")


def total_expense():
    total=0
    try:
        with open("expenses.csv", "r") as file:
            reader=csv.reader(file)
            for row in reader:
                total+=float(row[1])
        print(f"\n Total spent: ₹{total:.2f}")
    except FileNotFoundError:
        print("No expenses recorded yet.")

def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Spent")
        print("4. Exit")
        choice = input("Choose an option (1-4): ")

        if choice=="1":
            add_expense()
        elif choice=="2":
            view_expenses()
        elif choice=="3":
            total_expense()
        elif choice=="4":
            print("Exiting... Stay on budget! Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()
