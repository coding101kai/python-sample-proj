import csv
import os
from tabulate import tabulate

CSV_FILE = os.path.join(os.path.dirname(__file__), "expenses.csv")
FIELDNAMES = ["description", "category", "amount"]


def load_expenses():
    if not os.path.exists(CSV_FILE):
        return []

    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile, fieldnames=FIELDNAMES)
        return [
            {
                "description": row["description"],
                "category": row["category"],
                "amount": float(row["amount"]),
            }
            for row in reader
            if row["description"] or row["category"] or row["amount"]
        ]


def save_expenses(expenses):
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=FIELDNAMES)
        for expense in expenses:
            writer.writerow(
                {
                    "description": expense["description"],
                    "category": expense["category"],
                    "amount": f"{expense['amount']:.2f}",
                }
            )


expenses = load_expenses()


def add_expense():
    print("\n➕ RECORD NEW TRANSACTION:")
    description = input("Description: ").strip()
    category = input("Category: ").strip()
    amount_text = input("Amount: ").strip()

    try:
        amount = float(amount_text)
    except ValueError:
        print("❌ Error: Amount must be a valid number!")
        return

    expense = {
        "description": description,
        "amount": amount,
        "category": category,
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"✅ Expense added: {description} for ₱{amount:.2f} in {category}.")


def list_expenses():
    print("\n📋 CURRENT EXPENSE REPORT:")
    if not expenses:
        print("No expenses recorded yet.")
        return

    rows = []
    for item in expenses:
        rows.append([
            item["description"],
            item["category"],
            f"₱{item['amount']:.2f}",
        ])

    print(tabulate(rows, headers=["Description", "Category", "Amount"], tablefmt="grid"))


def show_summary():
    print("\n📈 EXPENSE SUMMARY:")
    if not expenses:
        print("No expenses recorded yet.")
        return

    total = sum(item["amount"] for item in expenses)
    category_totals = {}
    for item in expenses:
        category_totals[item["category"]] = category_totals.get(item["category"], 0) + item["amount"]

    print(f"Total spent: ₱{total:.2f}")
    print("By category:")
    for category, amount in sorted(category_totals.items()):
        print(f"  {category:<12} ₱{amount:>8.2f}")


def main():
    while True:
        print("\n--- 📝 PESO EXPENSE TRACKER ---")
        print("1) Add expense")
        print("2) View expenses")
        print("3) Show summary")
        print("4) Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("\n👋 Exiting application. Salamat!")
            break
        else:
            print("❌ Invalid entry! Please pick option 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
