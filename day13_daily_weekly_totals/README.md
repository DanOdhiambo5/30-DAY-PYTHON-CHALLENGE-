# Day 13: Daily and Weekly Farm Totals

## Objective
Calculate daily milk production and expenses, then calculate totals for a specific Monday-to-Sunday week.

## Features
- Stores sample milk and expense records in lists of dictionaries.
- Adds all milk records for a selected date, including multiple records on the same date.
- Adds all expenses for a selected date.
- Filters weekly milk and expense totals by a real date range.
- Finds the Monday and Sunday for the week containing the selected date.
- Displays daily and weekly farm reports.

## Python Concepts Practised
- Lists and dictionaries
- For loops and if statements
- Functions and return values
- Accumulator variables using +=
- Date parsing and date comparisons
- The datetime standard-library module

## How to Run
From this folder, run:

```bash
python daily_weekly_totals.py
```

## Sample Results
Using the included sample records and selected date 2026-11-24:

- Daily milk production: 27 litres
- Daily expenses: KSh 800
- Weekly milk production (23–29 November 2026): 103 litres
- Weekly expenses (23–29 November 2026): KSh 2,200

## Notes
The sample records are hard-coded for practice. The weekly report now filters records to the selected Monday-to-Sunday week instead of adding every record regardless of date.

## What I Learned
I practised using functions and loops to calculate totals, and using dates to select records belonging to a particular day or week.
## How to Run

1. Open PowerShell in the challenge repository.
2. Run the following command:

```powershell
python day13_daily_weekly_totals\daily_weekly_totals.py
```

3. The program displays the daily and weekly milk production and expense totals.
