# WEEK 2 - DAY 12: MILK PRODUCTION AND EXPENSE RECORDS

from datetime import date

# Store all milk and expense records while the program is running.
milk_records = []
expense_records = []


# Validate dates and accept only YYYY-MM-DD format.
def get_valid_date(prompt):
    while True:
        date_text = input(prompt).strip()
        try:
            date.fromisoformat(date_text)
            return date_text
        except ValueError:
            print("Please enter a valid date in YYYY-MM-DD format.")


# Accept numbers that are zero or greater.
def get_nonnegative_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number < 0:
                print("Please enter a value that is zero or greater.")
                continue
            return number
        except ValueError:
            print("Please enter a valid number.")


# Collect milk production records.
while True:
    print("\n--- MILK PRODUCTION RECORD ---")
    record_date = get_valid_date("Enter date (YYYY-MM-DD): ")
    morning = get_nonnegative_number("Enter morning milk production (litres): ")
    evening = get_nonnegative_number("Enter evening milk production (litres): ")

    # Keep each day's milk details together in one dictionary.
    milk_record = {
        "date": record_date,
        "morning": morning,
        "evening": evening
    }
    milk_records.append(milk_record)

    another = input("Add another milk record? (yes/no): ").strip().lower()
    if another != "yes":
        break


# Collect farm expense records.
while True:
    print("\n--- FARM EXPENSE RECORD ---")
    expense_date = get_valid_date("Enter expense date (YYYY-MM-DD): ")

    description = input("Enter expense description: ").strip()
    while not description:
        print("Expense description cannot be empty.")
        description = input("Enter expense description: ").strip()

    amount = get_nonnegative_number("Enter expense amount (KSh): ")

    # Store each expense as a separate dictionary.
    expense_record = {
        "date": expense_date,
        "expense": description,
        "amount": amount
    }
    expense_records.append(expense_record)

    another = input("Add another expense? (yes/no): ").strip().lower()
    if another != "yes":
        break


# Calculate total milk from all collected records.
total_milk = 0
for record in milk_records:
    total_milk += record["morning"] + record["evening"]


# Calculate total expenses from all collected records.
total_expenses = 0
for record in expense_records:
    total_expenses += record["amount"]


# Display each milk production record.
print("\n========== MILK PRODUCTION REPORT ==========")
for record in milk_records:
    daily_total = record["morning"] + record["evening"]
    print(f"Date: {record['date']}")
    print(f"Morning: {record['morning']:.2f} litres")
    print(f"Evening: {record['evening']:.2f} litres")
    print(f"Daily Total: {daily_total:.2f} litres")
    print("----------------------------------")


# Display each farm expense record.
print("\n========== FARM EXPENSE REPORT ==========")
for record in expense_records:
    print(f"Date: {record['date']}")
    print(f"Expense: {record['expense']}")
    print(f"Amount: KSh {record['amount']:.2f}")
    print("----------------------------------")


# Display the final totals.
print("\n========== FARM SUMMARY ==========")
print(f"Total Milk Produced: {total_milk:.2f} litres")
print(f"Total Farm Expenses: KSh {total_expenses:.2f}")
print("\nDay 12 program completed successfully!")
