# Testing Evidence – Personal Expense Tracker

The following test scenarios were performed to verify the main functionality of the application.

| Test No. | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Add an expense with a valid title, amount, category and date | Expense should be saved and displayed in the expense list | Expense saved and displayed successfully | Pass |
| 2 | Edit an existing expense | Updated expense details should be displayed | Expense updated successfully | Pass |
| 3 | Delete an existing expense | Selected expense should be removed from the list | Expense deleted successfully | Pass |
| 4 | Search expenses by title and filter by category | Only matching expenses should be displayed | Search and category filtering worked successfully | Pass |
| 5 | Set a monthly budget | Budget amount and remaining balance should be displayed | Monthly budget saved and displayed successfully | Pass |
| 6 | Export expenses to CSV | A CSV file containing expense records should download | CSV file downloaded and opened successfully in Excel | Pass |
| 7 | Restart the application | Previously saved expenses should remain available | Saved expenses remained available after restarting | Pass |
| 8 | Enter an invalid expense amount | Application should reject zero, negative or invalid amounts | Validation should prevent invalid amounts from being saved | Verify before submission |

## Testing Summary

The main application features were tested, including adding, editing and deleting expenses, searching and filtering records, setting a monthly budget, exporting CSV data and checking database persistence.

Additional edge-case testing should be completed before final submission.