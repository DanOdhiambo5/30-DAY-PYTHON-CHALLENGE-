# DAY 13: DAILY AND WEEKLY FARM TOTALS

# Store milk production records for different days.
# Each dictionary represents one day's milk production.
milk_records = [
    {"date": "2026-11-23", "morning": 12, "evening": 10},
    {"date": "2026-11-24", "morning": 15, "evening": 12},
    {"date": "2026-11-25", "morning": 14, "evening": 11},
    {"date": "2026-11-26", "morning": 16, "evening": 13},
]

# Store farm expenses for different days.
# Each dictionary represents one farm expense.
expense_records = [
    {"date": "2026-11-23", "description": "Animal feeds", "amount": 500},
    {"date": "2026-11-24", "description": "Veterinary", "amount": 800},
    {"date": "2026-11-25", "description": "Transport", "amount": 300},
    {"date": "2026-11-26", "description": "Animal feeds", "amount": 600},
]


# FUNCTION 1: Calculate total milk produced on a particular day.
def calculate_daily_milk(target_date):

    daily_total = 0

    # Loop through all milk records and find the requested date.
    for record in milk_records:

        if record["date"] == target_date:

            # Add morning and evening milk production.
            daily_total = record["morning"] + record["evening"]

    return daily_total


# FUNCTION 2: Calculate total expenses on a particular day.
def calculate_daily_expenses(target_date):

    daily_expenses = 0

    # Check every expense record for the requested date.
    for record in expense_records:

        if record["date"] == target_date:

            # Add the expense amount to the daily total.
            daily_expenses += record["amount"]

    return daily_expenses


# FUNCTION 3: Calculate total milk produced across all recorded days.
def calculate_weekly_milk():

    weekly_total = 0

    # Add morning and evening production from every record.
    for record in milk_records:

        weekly_total += record["morning"] + record["evening"]

    return weekly_total


# FUNCTION 4: Calculate total expenses across all recorded days.
def calculate_weekly_expenses():

    weekly_total = 0

    # Add all recorded farm expenses.
    for record in expense_records:

        weekly_total += record["amount"]

    return weekly_total


# FUNCTION 5: Display the daily farm report.
def display_daily_report(target_date):

    # Get milk production and expenses for the selected date.
    milk = calculate_daily_milk(target_date)
    expenses = calculate_daily_expenses(target_date)

    print("\n----- DAILY FARM REPORT -----")
    print("Date:", target_date)
    print("Milk produced:", milk, "litres")
    print("Total expenses: KSh", expenses)


# FUNCTION 6: Display the weekly farm report.
def display_weekly_report():

    # Calculate total milk and expenses for all available records.
    milk = calculate_weekly_milk()
    expenses = calculate_weekly_expenses()

    print("\n----- WEEKLY FARM REPORT -----")
    print("Total milk produced:", milk, "litres")
    print("Total expenses: KSh", expenses)


# MAIN PROGRAM: Run the reports.
selected_date = "2026-11-24"

display_daily_report(selected_date)
display_weekly_report()
