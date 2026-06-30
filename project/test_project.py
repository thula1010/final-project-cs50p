from project import (
    parse_record,
    get_balance,
    category_totals,
    top_category,
    Budget,
)

def test_parse_record_returns_dict():
    result = parse_record("2024-01-15,food,45.50,expense")
    assert isinstance(result, dict)


def test_parse_record_correct_keys():
    result = parse_record("2024-01-15,food,45.50,expense")
    assert set(result.keys()) == {"date", "category", "amount", "type"}


def test_parse_record_expense_values():
    result = parse_record("2024-01-15,food,45.50,expense")
    assert result["date"] == "2024-01-15"
    assert result["category"] == "food"
    assert result["amount"] == 45.5
    assert result["type"] == "expense"


def test_parse_record_income_values():
    result = parse_record("2024-02-01,salary,2000.00,income")
    assert result["category"] == "salary"
    assert result["amount"] == 2000.0
    assert result["type"] == "income"


def test_parse_record_amount_is_float():
    result = parse_record("2024-01-01,rent,800.00,expense")
    assert isinstance(result["amount"], float)


def test_parse_record_whole_number_amount():
    result = parse_record("2024-01-01,rent,800,expense")
    assert result["amount"] == 800.0


def test_get_balance_empty():
    result = get_balance([])
    assert result == 0


def test_get_balance():
    records = [
        {"date": "2024-01-01", "category": "salary",
            "amount": 1000.0, "type": "income"},
        {"date": "2024-01-05", "category": "food",
            "amount": 45.5,   "type": "expense"},
        {"date": "2024-01-07", "category": "rent",
            "amount": 400.0,  "type": "expense"},
    ]
    result = get_balance(records)
    assert result == 554.5


def test_category_totals():
    records = [
        {"date": "2024-01-01", "category": "food",
            "amount": 45.5,   "type": "expense"},
        {"date": "2024-01-02", "category": "food",
            "amount": 20.0,   "type": "expense"},
        {"date": "2024-01-03", "category": "rent",
            "amount": 800.0,  "type": "expense"},
        {"date": "2024-01-04", "category": "salary",
            "amount": 2000.0, "type": "income"},
    ]
    result = category_totals(records)
    assert result == {"food": 65.5, "rent": 800.0}


def test_category_totals_returns_dict():
    records = [{"date": "2024-01-01", "category": "food",
                "amount": 45.5, "type": "expense"}]
    result = category_totals(records)
    assert isinstance(result, dict)


def test_top_category():
    result = top_category({"food": 65.5, "rent": 800.0, "transport": 30.0})
    assert result == "rent"


def test_top_category_empty():
    result = top_category({})
    assert result == "No expenses"


def test_budget_add_record():
    budget = Budget()
    budget.add("2024-01-01,salary,2000.00,income")
    result = budget.records[0]
    assert result["category"] == "salary"
    assert result["amount"] == 2000.00


def test_budget_summary_has_balance():
    budget = Budget()
    budget.add("2024-01-01,salary,2000.00,income")
    budget.add("2024-01-05,food,45.50,expense")
    budget.add("2024-01-07,transport,15.00,expense")
    result = budget.summary()
    assert "$1939.50" in result


def test_budget_summary_has_top_category():
    budget = Budget()
    budget.add("2024-01-01,salary,2000.00,income")
    budget.add("2024-01-05,food,45.50,expense")
    budget.add("2024-01-07,transport,15.00,expense")
    result = budget.summary()
    assert "Top category: food" in result
