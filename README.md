# Expense Tracker

A simple Python command-line expense tracker to record spending and summarize totals.

## Setup

1. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   ```
2. Activate the virtual environment:
   ```bash
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the tracker:
   ```bash
   python tracker.py
   ```

## Project layout

- `tracker.py` - CLI entrypoint
- `.venv/` - isolated Python environment (not tracked)
- `.gitignore` - ignore environment and cache files
- `requirements.txt` - pinned package dependencies

## Data persistence

Expenses are saved to `expenses.csv` so recorded transactions survive when the program is closed and reopened.

## 🗄️ Data Model

The application utilizes an in-memory storage structure to manage records dynamically during execution. The data architecture is broken down as follows:

### 1. The Container (`expenses`)
* **Type:** `List`
* **Role:** Acts as the primary database table. It holds all individual expense entries sequentially, allowing the application to loop through, count, filter, or mathematically sum the values.

### 2. The Records (Individual Items)
* **Type:** `Dictionary`
* **Role:** Every single item inside the `expenses` list is structured as a dictionary. This enforces a key-value schema, ensuring each record has explicit, named fields rather than loose, unlabelled values.

### 3. Field Schemas & Keys
Each expense dictionary contains exactly three keys:

| Key | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `description` | `String` | What you bought / name of the transaction | `"Coffee"` |
| `amount` | `Float` | The numeric cost of the item | `150.00` |
| `category` | `String` | How you want to group your spending | `"Food"` |

---

### JSON Architecture Preview
Visually, a populated state of the data model looks like this:

```json
[
  {
    "description": "Coffee",
    "amount": 150.00,
    "category": "Food"
  },
  {
    "description": "Jeepney Fare",
    "amount": 15.00,
    "category": "Transport"
  }
]