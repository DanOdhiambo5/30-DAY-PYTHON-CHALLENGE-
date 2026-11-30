# DAY 13: DAILY AND WEEKLY FARM TOTALS

from datetime import date, timedelta

# Sample milk records for practising daily and weekly calculations.
milk_records = [
    {"date": "2026-11-23", "morning": 12, "evening": 10},
    {"date": "2026-11-24", "morning": 15, "evening": 12},
    {"date": "2026-11-25", "morning": 14, "evening": 11},
    {"date": "2026-11-26", "morning": 16, "evening": 13},
]

# Sample farm expense records.
expense_records = [
    {"date": "2026-11-23", "description": "Animal feeds", "amount": 500},
    {"date": "2026-11-24", "description": "Veterinary", "amount": 800},
    {"date": "2026-11-25", "description": "Transport", "amount": 300},
    {"date": "2026-11-26", "description": "Animal feeds", "amount": 600},
]


# Convert date text into date objects for reliable comparisons.
def parse_record_date(date_text):
    return date.fromisoformat(date_text)


# Add milk from every record matching the selected date.
def calculate_daily_milk(target_date):
    daily_total = 0
    for record in milk_records:
        if record["date"] == target_date:
            daily_total += record["morning"] + record["evening"]
    return daily_total


# Add every expense recorded on the selected date.
def calculate_daily_expenses(target_date):
    daily_expenses = 0
    for record in expense_records:
        if record["date"] == target_date:
            daily_expenses += record["amount"]
    return daily_expenses


# Add milk records within the selected Monday-to-Sunday period.
def calculate_weekly_milk(start_date, end_date):
    weekly_total = 0
    for record in milk_records:
        record_date = parse_record_date(record["date"])
        if start_date <= record_date <= end_date:
            weekly_total += record["morning"] + record["evening"]
    return weekly_total


# Add expenses within the selected Monday-to-Sunday period.
def calculate_weekly_expenses(start_date, end_date):
    weekly_total = 0
    for record in expense_records:
        record_date = parse_record_date(record["date"])
        if start_date <= record_date <= end_date:
            weekly_total += record["amount"]
    return weekly_total


# Display milk and expenses for one selected date.
def display_daily_report(target_date):
    milk = calculate_daily_milk(target_date)
    expenses = calculate_daily_expenses(target_date)

    print("\n----- DAILY FARM REPORT -----")
    print("Date:", target_date)
    print(f"Milk produced: {milk:.2f} litres")
    print(f"Total expenses: KSh {expenses:.2f}")


# Display totals for the Monday-to-Sunday week containing the selected date.
def display_weekly_report(selected_date):
    week_start = selected_date - timedelta(days=selected_date.weekday())
    week_end = week_start + timedelta(days=6)

    milk = calculate_weekly_milk(week_start, week_end)
    expenses = calculate_weekly_expenses(week_start, week_end)

    print("\n----- WEEKLY FARM REPORT -----")
    print(f"Week: {week_start} to {week_end}")
    print(f"Total milk produced: {milk:.2f} litres")
    print(f"Total expenses: KSh {expenses:.2f}")


# Choose a date and display its daily and weekly reports.
selected_date_text = "2026-11-24"
selected_date = parse_record_date(selected_date_text)

display_daily_report(selected_date_text)
display_weekly_report(selected_date)
