# Expense Tracker

A simple command-line expense tracker application that allows users to record expenses and save them to a CSV file.

## Features

- Add multiple expense entries with descriptions and amounts
- Data validation for monetary amounts
- Automatic CSV file creation with headers
- Append new expenses to existing CSV file
- Simple and intuitive command-line interface

## Usage

**1. Run the script:**
```bash
python expense_tracker.py
```

**2. Follow the prompts:**
   - Enter the expense description
   - Enter the expense amount (numeric value)
   - Choose whether to add more expenses or exit

3. The expenses will be saved to `expense.csv` in the same directory

## File Format

**The application creates/updates a CSV file with the following format:**
```csv
Expense,Amount
Coffee,3.50
Lunch,12.75
Transportation,5.00
```

## Requirements

- Python 3.x
- No external dependencies required

## Notes

- The CSV file is created automatically if it doesn't exist
- New expenses are appended to existing data
- Amounts are validated to ensure they are numeric values