# Personal Expense Tracker

## 1. Project Overview

The Personal Expense Tracker is a web application I developed to help users manage their daily expenses and monitor their spending.

The application allows users to add, edit, delete, search, and filter expense records. It also provides a dashboard where users can view their total spending, category-wise expenses, and monthly budget details.

I developed this project using Python and Flask, with SQLite as the database for storing expense information.

## 2. Technologies Used and Reasons for Choosing Them

| Technology | Purpose | Reason for Choosing |
|---|---|---|
| Python | Backend programming | Easy to understand and useful for application development |
| Flask | Web framework | Lightweight and simple to build routes and backend functionality |
| SQLite | Database | Easy to configure and stores data locally without a separate database server |
| HTML | Frontend structure | Used to create the application pages and forms |
| CSS | Frontend design | Used to style the dashboard and improve the user interface |
| JavaScript | Frontend interaction | Used for interactive features and chart handling |
| Chart.js | Data visualization | Used to display category-wise expenses in a doughnut chart |

## 3. Instructions to Run the Application

### Requirements

- Python installed on the computer.
- Visual Studio Code or another code editor.
- Required Python packages listed in `requirements.txt`.

### Step 1: Download the Project

Clone the GitHub repository:

```bash
git clone https://github.com/CharithaNese/personal-expense-tracker.git
```

Alternatively, download the repository as a ZIP file and extract it.

### Step 2: Open the Project Folder

Open the extracted `personal-expense-tracker` folder in Visual Studio Code.

### Step 3: Create and Activate the Environment

If using Anaconda:

```bash
conda create -n expense_tracker python=3.11
conda activate expense_tracker
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Open the Application

Open a web browser and visit:

http://127.0.0.1:5000

The expense tracker dashboard will open.

## 4. Assumptions Made

While developing the application, I made the following assumptions:

1. Every expense should have a title, amount, category, and date.
2. Expense amounts must be greater than zero.
3. Expense titles cannot be empty.
4. Users can select from predefined categories: Food, Travel, Shopping, Bills, Entertainment, and Others.
5. The monthly budget applies to the current calendar month.
6. The dashboard displays overall spending information, while search and filters are used to narrow down the expense list.
7. Multiple expenses with the same title and amount are allowed because they may represent separate transactions.
8. Expense information is stored locally using SQLite.

## 5. Features Completed

The following features have been implemented:

### Expense Management
- Add new expenses.
- Edit existing expense details.
- Delete expense records.
- Display expenses with the latest dates first.

### Dashboard
- Display total expenses.
- Display the number of expense records.
- Calculate category-wise spending.
- Identify the highest-spending category.
- Display current-month spending.

### Search and Filtering
- Search expenses by title.
- Filter expenses by category.
- Filter expenses using a start date and end date.

### Monthly Budget
- Set a monthly budget.
- Display the amount spent.
- Calculate the remaining budget.
- Display a warning when spending exceeds the budget.
- Show budget utilization through a progress bar.

### Data Visualization and Export
- Display category-wise spending using a doughnut chart.
- Export expense records into CSV format.
- Open exported CSV records in Microsoft Excel.

### Database
- Store expense records in SQLite.
- Store monthly budget information.
- Maintain saved records when the application is closed and restarted.

## 6. Known Issues and Incomplete Features

The current application meets its main requirements, but there are some areas that can be improved.

1. The application currently runs locally and is not deployed online.
2. User registration and login functionality have not been implemented.
3. CSV export currently downloads all expense records instead of only filtered records.
4. Currency calculations currently use floating-point storage. Using integer paise would improve precision for financial calculations.
5. Only predefined expense categories are available.
6. Automated unit tests have not yet been added.

These improvements can be considered in future versions.

## 7. Independent Thinking Questions

### Question 1: What assumptions did you make while developing the application?

I assumed that every expense should contain a title, amount, category, and date. I also assumed that expense amounts should be greater than zero and that users should select from the available categories.

The monthly budget is based on the current calendar month, and all expense records are stored locally using SQLite.

### Question 2: How would you handle duplicate expenses?

I would allow multiple expenses with the same title, amount, and date because users may have made separate transactions with identical details.

Instead of automatically deleting such records, I would consider displaying a warning asking users to confirm whether they are entering a duplicate transaction.

### Question 3: What happens if the user reduces the budget below the amount already spent?

The application should continue displaying the actual spending amount. If the budget is reduced below the amount already spent, the remaining budget becomes negative, and an over-budget warning should appear.

Existing expense records should not be deleted or modified when the budget changes.

### Question 4: What would you improve if you had two additional days?

If I had two additional days, I would focus on improving the application by:

- Adding automated testing using Python testing frameworks.
- Improving financial calculation accuracy.
- Adding monthly and yearly expense reports.
- Improving the user interface.
- Adding user authentication.
- Deploying the application online.

### Question 5: What was the most challenging part of the project, and how did you solve it?

One of the challenging parts was connecting the dashboard with backend data and displaying the correct information.

I also faced some issues while working with HTML, CSS, and JavaScript, especially when displaying chart information and updating the budget progress bar.

I worked through these issues by reviewing the code, correcting the data handling, and testing the application again.

This helped me understand how the frontend, backend, and database work together in a web application.

## 8. Application Screenshots

### Expense Tracker Dashboard

![Dashboard](screenshots/1.dashboard.png)

### Monthly Budget Tracker

![Budget Tracker](screenshots/2.budget_tracker.png)

### Expense List

![Expense List](screenshots/3.expense_list.png)

## 9. Learning Outcomes

Through this project, I gained practical experience in:

- Developing a web application using Flask.
- Connecting Python with SQLite.
- Implementing CRUD operations.
- Working with search and filtering.
- Creating dashboard visualizations.
- Exporting data into CSV format.
- Debugging and testing application functionality.

## 10. AI Assistance Disclosure

I used AI-assisted tools for programming guidance, debugging, understanding errors, and improving documentation. I reviewed the code, made changes during development, and tested the main application features locally to understand how they work.