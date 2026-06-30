def parse_record(line):
    date, category, amount, record_type = [
        part.strip() for part in line.split(",")
    ]
    """
    Parse a CSV transaction string into a dictionary.
    """

    return {
        "date": date,
        "category": category,
        "amount": float(amount),
        "type": record_type
    }

def get_balance(records):
    """
    Calculate net balance: total income minus total expenses.

    Args:
        records (list): list of dicts from parse_record()

    Returns:
        float: net balance

    >>> records = [
    ...     {"date": "2024-01-01", "category": "salary", "amount": 1000.0, "type": "income"},
    ...     {"date": "2024-01-05", "category": "food",   "amount": 45.5,   "type": "expense"},
    ...     {"date": "2024-01-07", "category": "rent",   "amount": 400.0,  "type": "expense"},
    ... ]
    >>> get_balance(records)
    554.5
    """
    balance = 0
    for record in records:
        if record["type"] == "income":
            balance += record["amount"]
        elif record["type"] == "expense":
            balance -= record["amount"]
    return balance


def category_totals(records):
    """
    Sum expenses grouped by category. Ignore income records.

    Args:
        records (list): list of dicts from parse_record()

    Returns:
        dict: {category: total_spent, ...}

    >>> records = [
    ...     {"date": "2024-01-01", "category": "food",   "amount": 45.5,   "type": "expense"},
    ...     {"date": "2024-01-02", "category": "food",   "amount": 20.0,   "type": "expense"},
    ...     {"date": "2024-01-03", "category": "rent",   "amount": 800.0,  "type": "expense"},
    ...     {"date": "2024-01-04", "category": "salary", "amount": 2000.0, "type": "income"},
    ... ]
    >>> category_totals(records)
    {'food': 65.5, 'rent': 800.0}
    """
    totals = {}
    for record in records:
        category = record["category"]
        if record["type"] == "income":
            continue
        if category not in totals:
            totals[category] = 0
        totals[category] += record["amount"]
    return totals


def top_category(totals):
    """
    Return the category name with the highest total spending.

    Args:
        totals (dict): category totals from category_totals()

    Returns:
        str: category name, or "No expenses" if totals is empty

    >>> top_category({'food': 65.5, 'rent': 800.0, 'transport': 30.0})
    'rent'
    >>> top_category({})
    'No expenses'
    """
    if totals == {}:
        return "No expenses"
    top_name = ""
    top_amount = 0
    for category, amount in totals.items():
        if amount > top_amount:
            top_amount = amount
            top_name = category
    return top_name


class Budget:
    """Manages a list of financial records and generates reports."""

    def __init__(self):
        self.records = []

    def add(self, line):
        self.records.append(parse_record(line))

    def summary(self):
        balance = get_balance(self.records)
        totals = category_totals(self.records)
        top = top_category(totals)

        lines = [
            "=== BudgetBuddy Summary ===",
            f"Balance:      ${balance:.2f}",
            f"Top category: {top}",
            "",
            "Category Breakdown:",
        ]
        for category, total in totals.items():
            lines.append(f"  {category:<16} ${total:.2f}")

        return "\n".join(lines)


# sampledata
SAMPLE_DATA = [
    "2024-01-01,salary,2000.00,income",
    "2024-01-05,food,45.50,expense",
    "2024-01-07,transport,15.00,expense",
    "2024-01-10,food,30.00,expense",
    "2024-01-12,rent,800.00,expense",
    "2024-01-15,entertainment,60.00,expense",
    "2024-01-20,food,25.00,expense",
    "2024-02-01,salary,2000.00,income",
    "2024-02-03,rent,800.00,expense",
    "2024-02-06,food,55.00,expense",
]

# main


def main():
    budget = Budget()

    for line in SAMPLE_DATA:
        budget.add(line)

    while True:
        print("\n=== BudgetBuddy ===")
        print("1. Add record")
        print("2. View balance")
        print("3. Category breakdown")
        print("4. Top spending category")
        print("5. Full summary")
        print("6. Exit")

        choice = input("\nChoice: ").strip()

        if choice == "1":
            line = input(
                "Enter record (YYYY-MM-DD,category,amount,type): ").strip()
            budget.add(line)
            print("Record added.")

        elif choice == "2":
            balance = get_balance(budget.records)
            print(f"\nBalance: ${balance:.2f}")

        elif choice == "3":
            totals = category_totals(budget.records)
            if not totals:
                print("No expenses recorded.")
            else:
                print("\nCategory Breakdown:")
                for category, total in totals.items():
                    print(f"  {category:<16} ${total:.2f}")

        elif choice == "4":
            totals = category_totals(budget.records)
            top = top_category(totals)
            print(f"\nTop spending category: {top}")

        elif choice == "5":
            print(budget.summary())

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Enter 1-6.")


if __name__ == "__main__":
    main()
