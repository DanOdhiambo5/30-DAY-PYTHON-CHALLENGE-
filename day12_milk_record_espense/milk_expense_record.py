milk_records = []
expense_records = []

milk_record = {
    "date": "2026-11-27",
    "morning": 25.5,
    "evening": 20.0
}

expense_record = {
    "date": "2026-11-27",
    "item": "Animal feed",
    "amount": 1500
}

milk_records.append(milk_record)
expense_records.append(expense_record)

print("Milk Records:", milk_records)
print("Expense Records:", expense_records)

milk_records = []

date = input("Enter date: ")
morning = float(input("Enter morning milk production (litres): "))
evening = float(input("Enter evening milk production (litres): "))

milk_record = {
    "date": date,
    "morning": morning,
    "evening": evening
}

milk_records.append(milk_record)

print("\nMilk record saved successfully!")
print(milk_records)

expense_records = []

date = input("Enter expense date: ")
expense = input("Enter expense description: ")
amount = float(input("Enter expense amount (KSh): "))

expense_record = {
    "date": date,
    "expense": expense,
    "amount": amount
}

expense_records.append(expense_record)

print("\nExpense record saved successfully!")
print(expense_records)

total_milk = morning + evening

print("Total Milk Produced:", total_milk, "litres")

total_expenses = amount

print("Total Expenses: KSh", total_expenses)