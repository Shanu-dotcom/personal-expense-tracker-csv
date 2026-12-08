# Personal Expense Tracker with CSV

## Project Overview
A beginner-friendly Python menu program to record daily expenses, store them in a CSV file, view and filter expenses, and calculate category-wise spending summaries.

## Features
- Add expenses with date, category, description, and amount
- Validate dates in `YYYY-MM-DD` format
- Reject invalid and negative amounts
- View all saved expenses
- Filter expenses by category or month
- Display category totals, grand total, and biggest single expense
- Save data in `expenses.csv` so it remains available after restarting

## Requirements
- Python 3.10 or newer
- Uses only built-in modules: `csv`, `datetime`, `collections`, and `pathlib`

## Files
- `expense_tracker.py` - Main Python program
- `expenses.csv` - Sample expense data (10 made-up entries)

## How to Run
1. Keep `expense_tracker.py` and `expenses.csv` in the same folder.
2. Open a terminal in that folder.
3. Run:

   ```bash
   python expense_tracker.py
   ```

4. Choose an option from the menu.
5. Select `5. Quit` to exit.

If `expenses.csv` is missing, the program creates it with the required header automatically.

## CSV Format
The CSV file uses these columns:

`date,category,description,amount`

All sample entries are fictional and do not contain real bank details.

## Testing
Try adding an expense, viewing all entries, filtering by category and month, and checking the summary. Quit and run the program again to confirm that saved entries remain available.

## One Problem Fixed
The program handles a missing CSV file by creating it with the correct header. It also checks date and amount input before saving an expense.
