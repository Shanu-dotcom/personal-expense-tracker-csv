import csv
from datetime import datetime
from collections import defaultdict
from pathlib import Path

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


def create_file():
    """Create the CSV file with a header if it does not exist."""
    if not Path(FILE).exists():
        with open(FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    """Load all expenses from the CSV file."""
    create_file()
    with open(FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_expense(row):
    """Save one expense to the CSV file."""
    create_file()
    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(row)


def add_expense():
    print("\n--- Add Expense ---")
    date_text = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    category = input("Enter category (Food/Travel/Study/Bills/Fun): ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    description = input("Enter description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: ").strip())
        if amount < 0:
            print("Amount cannot be negative.")
            return
    except ValueError:
        print("Please enter a valid number for the amount.")
        return

    row = {
        "date": date_text,
        "category": category.title(),
        "description": description,
        "amount": f"{amount:.2f}"
    }
    save_expense(row)
    print("Expense saved successfully!")


def display_expenses(rows):
    if not rows:
        print("No expenses found.")
        return

    print("\n{:<12} {:<14} {:<25} {:>10}".format(
        "Date", "Category", "Description", "Amount"
    ))
    print("-" * 65)
    for row in rows:
        print("{:<12} {:<14} {:<25} {:>10}".format(
            row["date"], row["category"][:14],
            row["description"][:25], row["amount"]
        ))


def view_all():
    print("\n--- All Expenses ---")
    display_expenses(load_expenses())


def filter_expenses():
    rows = load_expenses()
    print("\n1. Filter by category")
    print("2. Filter by month")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        category = input("Enter category: ").strip().lower()
        filtered = [r for r in rows if r["category"].lower() == category]
        display_expenses(filtered)
    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()
        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month. Please use YYYY-MM.")
            return
        filtered = [r for r in rows if r["date"][:7] == month]
        display_expenses(filtered)
    else:
        print("Invalid choice.")


def show_summary():
    rows = load_expenses()
    if not rows:
        print("No expenses available for summary.")
        return

    totals = defaultdict(float)
    for row in rows:
        totals[row["category"]] += float(row["amount"])

    print("\n--- Expense Summary ---")
    for category, total in sorted(totals.items()):
        print(f"{category}: {total:.2f}")

    grand_total = sum(float(row["amount"]) for row in rows)
    biggest = max(rows, key=lambda row: float(row["amount"]))

    print(f"Grand Total: {grand_total:.2f}")
    print(
        "Biggest Expense: {} - {} ({:.2f})".format(
            biggest["description"],
            biggest["category"],
            float(biggest["amount"])
        )
    )


def main():
    create_file()
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Summary")
        print("5. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print("Thank you for using Personal Expense Tracker!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
