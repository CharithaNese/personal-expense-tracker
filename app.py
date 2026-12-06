
from flask import Flask, render_template, request, redirect, url_for, flash, Response
from database import get_db_connection, create_table
from datetime import date
from decimal import Decimal, InvalidOperation
import csv
from io import StringIO

app = Flask(__name__)
app.secret_key = "expense_tracker_secret_key"

create_table()

CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Entertainment",
    "Others"
]


# Validate expense details
def validate_expense_form():
    title = request.form.get("title", "").strip()
    amount_text = request.form.get("amount", "").strip()
    category = request.form.get("category", "")
    expense_date = request.form.get("expense_date", "")
    description = request.form.get("description", "").strip()

    if not title:
        flash("Expense title cannot be empty!")
        return None

    try:
        amount = Decimal(amount_text)

        if not amount.is_finite() or amount <= 0:
            raise ValueError

    except (InvalidOperation, ValueError):
        flash("Enter a valid amount greater than zero!")
        return None

    if category not in CATEGORIES:
        flash("Please select a valid category!")
        return None

    try:
        date.fromisoformat(expense_date)
    except (ValueError, TypeError):
        flash("Please enter a valid expense date!")
        return None

    return title, float(amount), category, expense_date, description


# Home page and dashboard
@app.route("/")
def home():

    search = request.args.get("search", "").strip()
    selected_category = request.args.get("category", "")
    start_date = request.args.get("start_date", "")
    end_date = request.args.get("end_date", "")

    # Validate date filters
    try:
        if start_date:
            date.fromisoformat(start_date)

        if end_date:
            date.fromisoformat(end_date)

    except ValueError:
        flash("Invalid filter date!")
        return redirect(url_for("home"))

    if start_date and end_date and start_date > end_date:
        flash("Start date cannot be after end date!")
        return redirect(url_for("home"))

    connection = get_db_connection()

    # Search and filter
    query = "SELECT * FROM expenses WHERE 1=1"
    parameters = []

    if search:
        query += " AND title LIKE ?"
        parameters.append("%" + search + "%")

    if selected_category:
        if selected_category not in CATEGORIES:
            connection.close()
            flash("Invalid category!")
            return redirect(url_for("home"))

        query += " AND category = ?"
        parameters.append(selected_category)

    if start_date:
        query += " AND expense_date >= ?"
        parameters.append(start_date)

    if end_date:
        query += " AND expense_date <= ?"
        parameters.append(end_date)

    query += " ORDER BY expense_date DESC, id DESC"

    expenses = connection.execute(
        query, parameters
    ).fetchall()

    # All-time dashboard
    all_expenses = connection.execute(
        "SELECT * FROM expenses"
    ).fetchall()

    total_spent = sum(
        float(e["amount"]) for e in all_expenses
    )

    expense_count = len(all_expenses)

    category_totals = {}

    for category in CATEGORIES:
        category_totals[category] = sum(
            float(e["amount"])
            for e in all_expenses
            if e["category"] == category
        )

    highest_category = (
        max(category_totals, key=category_totals.get)
        if total_spent > 0 else "None"
    )

    # Current month spending
    current_month = date.today().strftime("%Y-%m")

    monthly_result = connection.execute(
        """
        SELECT COALESCE(SUM(amount), 0) AS total
        FROM expenses
        WHERE substr(expense_date, 1, 7) = ?
        """,
        (current_month,)
    ).fetchone()

    monthly_spent = float(monthly_result["total"])

    # Current month's budget
    budget = connection.execute(
        "SELECT amount FROM budgets WHERE month = ?",
        (current_month,)
    ).fetchone()

    budget_amount = float(budget["amount"]) if budget else 0.0

    remaining_budget = budget_amount - monthly_spent

    is_over_budget = (
        budget_amount > 0 and monthly_spent > budget_amount
    )

    connection.close()

    return render_template(
        "index.html",
        expenses=expenses,
        categories=CATEGORIES,
        total_spent=total_spent,
        expense_count=expense_count,
        category_totals=category_totals,
        highest_category=highest_category,
        current_month=current_month,
        monthly_spent=monthly_spent,
        budget_amount=budget_amount,
        remaining_budget=remaining_budget,
        is_over_budget=is_over_budget,
        search=search,
        selected_category=selected_category,
        start_date=start_date,
        end_date=end_date
    )


# Add expense
@app.route("/add", methods=["POST"])
def add_expense():

    expense_data = validate_expense_form()

    if expense_data is None:
        return redirect(url_for("home"))

    title, amount, category, expense_date, description = expense_data

    connection = get_db_connection()

    connection.execute(
        """
        INSERT INTO expenses
        (title, amount, category, expense_date, description)
        VALUES (?, ?, ?, ?, ?)
        """,
        (title, amount, category, expense_date, description)
    )

    connection.commit()
    connection.close()

    flash("Expense added successfully!")

    return redirect(url_for("home"))


# Edit expense
@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
def edit_expense(expense_id):

    connection = get_db_connection()

    expense = connection.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (expense_id,)
    ).fetchone()

    if expense is None:
        connection.close()
        flash("Expense not found!")
        return redirect(url_for("home"))

    if request.method == "POST":

        expense_data = validate_expense_form()

        if expense_data is None:
            connection.close()
            return redirect(
                url_for("edit_expense", expense_id=expense_id)
            )

        title, amount, category, expense_date, description = expense_data

        connection.execute(
            """
            UPDATE expenses
            SET title = ?, amount = ?, category = ?,
                expense_date = ?, description = ?
            WHERE id = ?
            """,
            (title, amount, category, expense_date,
             description, expense_id)
        )

        connection.commit()
        connection.close()

        flash("Expense updated successfully!")

        return redirect(url_for("home"))

    connection.close()

    return render_template(
        "edit_expense.html",
        expense=expense,
        categories=CATEGORIES
    )


# Delete expense
@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):

    connection = get_db_connection()

    cursor = connection.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()
    connection.close()

    if cursor.rowcount > 0:
        flash("Expense deleted successfully!")
    else:
        flash("Expense not found!")

    return redirect(url_for("home"))


# Set monthly budget
@app.route("/budget", methods=["POST"])
def set_budget():

    budget_text = request.form.get("budget", "").strip()

    try:
        budget = Decimal(budget_text)

        if not budget.is_finite() or budget <= 0:
            raise ValueError

    except (InvalidOperation, ValueError):
        flash("Enter a valid budget greater than zero!")
        return redirect(url_for("home"))

    current_month = date.today().strftime("%Y-%m")

    connection = get_db_connection()

    connection.execute(
        """
        INSERT INTO budgets (month, amount)
        VALUES (?, ?)
        ON CONFLICT(month)
        DO UPDATE SET amount = excluded.amount
        """,
        (current_month, float(budget))
    )

    connection.commit()
    connection.close()

    flash("Monthly budget saved successfully!")

    return redirect(url_for("home"))


# Export expenses to CSV
@app.route("/export")
def export_expenses():

    connection = get_db_connection()

    expenses = connection.execute(
        """
        SELECT title, amount, category, expense_date, description
        FROM expenses
        ORDER BY expense_date DESC, id DESC
        """
    ).fetchall()

    connection.close()

    output = StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Title",
        "Amount",
        "Category",
        "Date",
        "Description"
    ])

    for expense in expenses:
        writer.writerow([
            expense["title"],
            expense["amount"],
            expense["category"],
            expense["expense_date"],
            expense["description"] or ""
        ])

    response = Response(
        "\ufeff" + output.getvalue(),
        mimetype="text/csv"
    )

    response.headers["Content-Disposition"] = (
        "attachment; filename=expenses.csv"
    )

    return response


if __name__ == "__main__":
    app.run(debug=True)
