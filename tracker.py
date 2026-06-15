# tracker.py

# 1. Global database
expenses = []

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
    print("✅ Expense added.")

def list_expenses():
    print("\n📋 CURRENT EXPENSE REPORT:")
    if not expenses:
        print("No expenses recorded yet.")
        return

    for item in expenses:
        print(f"{item['description']} - {item['category']} - ₱{item['amount']:.2f}")

def main():
    while True:
        print("\n--- 📝 PESO EXPENSE TRACKER ---")
        print("1) Add expense")
        print("2) View expenses")
        print("3) Quit")
        
        choice = input("Choose an option: ").strip()
        
        if choice == "1":
            add_expense()
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            print("\n👋 Exiting application. Salamat!")
            break
        else:
            print("❌ Invalid entry! Please pick option 1, 2, or 3.")

if __name__ == "__main__":
    main()