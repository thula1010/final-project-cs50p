# BudgetBuddy

#### Video Demo: https://youtu.be/TZT0BHsNQdc

#### Description:

BudgetBuddy is a command-line personal finance tracker written in Python. The program helps users record simple financial transactions, calculate their current balance, view spending totals by category, and identify their highest spending category. I created this project because budgeting is a practical daily problem, especially for students who want to understand where their money is going without using a complicated spreadsheet or banking app.

The program starts with a small set of sample financial records so that users can immediately test its features. Each record follows a CSV-style format: `YYYY-MM-DD,category,amount,type`. The type must be either `income` or `expense`. For example, a salary payment can be entered as: `2000-12-12,salary,2000,income`, while a food purchase can be entered as: `2000-12-15,food,1000,expense`

The program then parses each line into a dictionary containing the date, category, amount, and transaction type.

The main file, `project.py`, contains all of the program's core functionality. The `parse_record()` function converts a user's input into a structured dictionary and converts the amount into a floating-point number. The `get_balance()` function calculates the user's net balance by adding income and subtracting expenses. The `category_totals()` function groups expenses by category while ignoring income records. The `top_category()` function returns the category with the highest spending total, or `No expenses` if no expenses exist.

I also implemented a `Budget` class that stores financial records and generates formatted summary reports. This class helps organize the program and keeps related functionality together.

The application runs through a menu-driven interface inside the `main()` function. Users can:

- Add a new transaction
- View their current balance
- View spending totals by category
- Identify their top spending category
- Generate a complete financial summary
- Exit the program

I chose a command-line interface because it keeps the project simple while focusing on Python fundamentals such as functions, loops, conditionals, dictionaries, lists, classes, and user input handling.

The file `test_project.py` contains automated tests written using `pytest`. These tests verify that records are parsed correctly, amounts are converted to floats, balances are calculated accurately, category totals are generated correctly, top spending categories are identified properly, and the `Budget` class behaves as expected. Automated testing helps ensure that future changes do not break existing functionality.

One design decision I made was to store transactions as dictionaries instead of lists or tuples. Dictionaries make the code easier to understand because values can be accessed through descriptive keys such as `"amount"` and `"type"`. Another design choice was separating calculation logic from the user interface. This allows functions to be tested independently without requiring user interaction, making the project easier to maintain and extend.

Another design consideration was how to represent financial records internally. I considered creating a separate Transaction class for each record, but I decided to use dictionaries instead. Since each transaction only contains four fields, dictionaries provide a simpler solution while keeping the code easy to understand. This approach also allowed me to focus more on data processing and analysis rather than creating a complex object hierarchy.

Overall, BudgetBuddy is a small but practical budgeting application that demonstrates core programming concepts learned throughout CS50P while providing a useful tool for tracking personal finances.
