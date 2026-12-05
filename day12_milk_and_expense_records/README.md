# Week 2 - Day 12: Milk Production and Expense Records

## Project Overview
A command-line Python exercise for collecting dairy milk production and farm expense records, then displaying totals.

Records are stored in lists of dictionaries while the program is running. This version does not yet save records permanently to a file.

## Features
- Record morning and evening milk production.
- Add multiple milk production records.
- Record multiple farm expenses.
- Validate dates using the YYYY-MM-DD format.
- Reject invalid numbers and negative quantities or expenses.
- Require an expense description.
- Display individual milk and expense records.
- Calculate total milk production and total expenses.

## Python Concepts Practised
- Lists and dictionaries
- User input and type conversion
- While loops and for loops
- Conditional statements and break
- Functions and return values
- Input validation with try and except
- Accumulator variables and f-strings

## Project Structure
```text
day12_milk_and_expense_records/
├── README.md
└── milk_expense_records.py
```

## Requirements
- Python 3.x
- No external packages are required.

## How to Run
Open a terminal in this folder and run:

```bash
python milk_expense_records.py
```

Enter dates in YYYY-MM-DD format. The program will ask whether you want to add more milk or expense records.

## Important Note
Records are held in memory and will be cleared when the program closes. Saving records permanently to CSV is a possible future improvement.

## Learning Outcome
Practised collecting, validating, storing, looping through, and summarising farm records using Python lists, dictionaries, loops, and functions.

## How to Run

1. Open PowerShell in the main challenge repository.
2. Run the following command:

```powershell
python day12_milk_and_expense_records\milk_expense_records.py
```

3. Follow the prompts to enter milk production records and farm expenses.
4. The program will calculate and display the totals.

## Important Notes

- Dates must use the YYYY-MM-DD format.
- Milk quantities and expenses cannot be negative.
- You can enter multiple milk production records and expenses.
- Records are stored in memory and are not saved after the program exits.
- No external Python packages are required.

---
**30-Day Python Challenge | Week 2 | Day 12**
