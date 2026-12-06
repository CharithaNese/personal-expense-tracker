# Personal Expense Tracker

## About the Project

I developed this Personal Expense Tracker to make it easier to record and manage daily expenses. The application allows users to add their expenses, update or delete records, and view their spending details in one place.

I used Python and Flask for the backend and SQLite to store the expense details. I also added a dashboard to make it easier to understand spending patterns.

## Features I Implemented

- Added functionality to record daily expenses.
- Provided options to edit and delete expense records.
- Displayed total spending and the number of expenses.
- Organized expenses into categories such as Food, Travel, Shopping, Bills, Entertainment, and Others.
- Added a search option to find expenses by title.
- Added category and date filters.
- Implemented a monthly budget option.
- Displayed the remaining budget and an alert when spending exceeds the budget.
- Added a doughnut chart to show category-wise spending.
- Provided an option to download expense details as a CSV file.
- Used SQLite to save expense records even after closing the application.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Chart.js

## Project Folder Structure

```text
personal-expense-tracker/
│
├── app.py
├── database.py
├── expenses.db
├── requirements.txt
├── README.md
├── .gitignore
│
└── templates/
    ├── index.html
    └── edit_expense.html
```

## How I Run the Project

I created a Python environment and installed the required dependencies.

First, I activate my environment:

```bash
conda activate expense_tracker
```

Then I open my project directory:

```bash
cd /d C:\Users\ncharitha\personal-expense-tracker
```

I install the dependencies:

```bash
pip install -r requirements.txt
```

Finally, I start the application:

```bash
python app.py
```

The application runs locally at:

http://127.0.0.1:5000

## Database Details

I used SQLite for storing expense information.

The database contains two tables:

**Expenses**
- ID
- Title
- Amount
- Category
- Expense Date
- Description

**Budgets**
- ID
- Month
- Budget Amount

## Testing Performed

I tested the main features of the application during development.

| Functionality | Result |
|---|---|
| Adding expenses | Passed |
| Editing expenses | Passed |
| Deleting expenses | Passed |
| Searching expenses | Passed |
| Category filtering | Passed |
| Date filtering | Passed |
| Setting monthly budget | Passed |
| Budget warning | Passed |
| Doughnut chart | Passed |
| CSV export | Passed |
| Saving data in SQLite | Passed |
| Decimal amount entry | Passed |

## Challenges I Worked On

During development, I faced a few issues with the Flask application and its frontend.

- Fixed errors in HTML and CSS while updating the dashboard.
- Worked on connecting the Flask routes with the frontend.
- Fixed issues while displaying chart data using JavaScript.
- Improved the budget progress bar.
- Checked that expense information remained available after restarting the application.

These helped me understand how the frontend, backend, and database work together.

## What I Learned

While building this project, I learned how to:

- Develop a basic web application using Flask.
- Connect Python with an SQLite database.
- Perform insert, update, delete, and read operations.
- Work with search and filtering.
- Display data using charts.
- Export records into CSV format.
- Test and debug application errors.

## Future Improvements

In the future, I would like to add user login, monthly reports, PDF downloads, and cloud database support.

## Development Support

I used AI assistance for guidance, debugging, and understanding certain parts of the implementation. I reviewed and tested the application while developing it.

## Application Screenshots

### 1. Expense Tracker Dashboard
![Dashboard](screenshots/1.dashboard.png)

### 2. Monthly Budget Tracker
![Budget Tracker](screenshots/2.budget_tracker.png)

### 3. Expense List
![Expense List](screenshots/3.expense_list.png)
