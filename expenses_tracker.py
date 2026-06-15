import csv
import os
from datetime import datetime

CSV_FILE = os.path.join(os.path.dirname(__file__), "expenses.csv")
FIELDNAMES = ["date", "category", "amount", "description"]


def load_expenses():
    if not os.path.exists(CSV_FILE):
        return []

    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile, fieldnames=FIELDNAMES)
        return [
            {
                "date": row["date"],
                "category": row["category"],
                "amount": float(row["amount"]),
                "description": row["description"],
            }
            for row in reader
            if row["date"]
        ]


def save_expenses(expenses):
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=FIELDNAMES)
        for expense in expenses:
            writer.writerow(
                {
                    "date": expense["date"],
                    "category": expense["category"],
                    "amount": f"{expense["amount"]:.2f}",
                    "description": expense["description"],
                }
            )


def format_expense(expense):
    return (
        f"{expense['date']} | "
        f"{expense['category']:<12} | "
        f"${expense['amount']:>8.2f} | "
        f"{expense['description']}"
    )


def get_user_input(prompt, default=None):
    user_value = input(prompt).strip()
    return user_value if user_value else default


def add_expense(expenses):
    print("\nAdd a new expense")
    date_text = get_user_input(
        "Date (YYYY-MM-DD, leave blank for today): ",
        datetime.today().strftime("%Y-%m-%d"),
    )

    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    category = get_user_input("Category: ", "Misc").title()
    amount_text = input("Amount: ").strip()
    if not amount_text:
        print("Amount is required.")
        return

    try:
        amount = float(amount_text)
    except ValueError:
        print("Please enter a valid number for the amount.")
        return

    description = get_user_input("Description: ", "-")

    expenses.append(
        {
            "date": date_text,
            "category": category,
            "amount": amount,
            "description": description,
        }
    )
    save_expenses(expenses)
    print("Expense saved.\n")


def show_summary(expenses):
    if not expenses:
        print("\nNo expenses recorded yet. Add one to see your summary.\n")
        return

    total = sum(item["amount"] for item in expenses)
    category_totals = {}
    for item in expenses:
        category_totals[item["category"]] = category_totals.get(item["category"], 0) + item["amount"]

    print("\nExpense Summary")
    print("--------------")
    print(f"Total expenses: ${total:.2f}")
    print("By category:")
    for category, amount in sorted(category_totals.items()):
        print(f"  {category:<12} $ {amount:>8.2f}")
    print()


def list_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.\n")
        return

    print("\nDate       | Category     |    Amount | Description")
    print("---------------------------------------------------")
    for expense in expenses:
        print(format_expense(expense))
    print()


def main():
    expenses = load_expenses()

    menu = (
        "\nExpense Tracker\n"
        "1) Add expense\n"
        "2) List expenses\n"
        "3) Show summary\n"
        "4) Quit\n"
    )

    while True:
        print(menu)
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
