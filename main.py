
import pandas as pd
import matplotlib.pyplot as plt
import csv
import os

from datetime import date

import expense_functions as functions


class ExpenseTracker:

    def __init__(self, budget):

        self.budget = budget
        self.expenses = []
        self.filename = "expenses.csv"

    # Load expenses from CSV file
    def load_expenses(self):

        try:

            df = pd.read_csv(self.filename)

            for _, row in df.iterrows():

                self.expenses.append({
                    "date": str(row["date"]),
                    "amount": float(row["amount"]),
                    "category": str(row["category"]),
                    "note": str(row["note"])
                })

            print("\nPrevious expenses loaded successfully!")

        except FileNotFoundError:

            print("\nNo previous expense file found. Starting fresh.")

        except (ValueError, KeyError, pd.errors.ParserError) as e:

            print("Error reading CSV file:", e)
            self.expenses = []

    # Option 1: Add expense
    def add_expense(self):

        try:

            amount = float(input("\nEnter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero!")
                return

            category = input("Enter category (Food, Travel, Study, Fun, Other): ").strip()

            # Check category
            category_match = {
                item.lower(): item
                for item in functions.CATEGORIES
            }

            if category.lower() not in category_match:
                print("Invalid category! Please enter a valid category.")
                return

            category = category_match[category.lower()]

            note = input("Enter note: ").strip()

            expense = {
                "date": str(date.today()),
                "amount": amount,
                "category": category,
                "note": note
            }

            self.expenses.append(expense)

            print("\nExpense added successfully!")

        except ValueError:

            print("Invalid amount! Please enter a number.")

    # Option 2: Show all expenses
    def show_expenses(self):

        print("\n----- ALL EXPENSES -----")

        if len(self.expenses) == 0:
            print("No expenses recorded.")
            return

        for i, expense in enumerate(self.expenses, start=1):

            print("\nExpense:", i)
            print("Date:", expense["date"])
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            print("Note:", expense["note"])

    # Option 3: Show summary
    def show_summary(self):

        total = functions.calculate_total(self.expenses)

        left = functions.money_left(
            self.budget, self.expenses
        )

        percentage = functions.budget_percentage(
            self.budget, self.expenses
        )

        print("\n----- EXPENSE SUMMARY -----")
        print("Monthly budget:", self.budget)
        print("Total spent:", total)
        print("Money left:", left)
        print("Budget used: {:.2f}%".format(percentage))

    # Option 4: Piggy's mood
    def show_mood(self):

        mood, message = functions.piggy_mood(
            self.budget, self.expenses
        )

        print("\n----- PIGGY'S MOOD -----")

        if mood == "Happy":
            print("🐷 Piggy is Happy:", message)

        elif mood == "Okay":
            print("🐷 Piggy is Okay:", message)

        elif mood == "Worried":
            print("🐷 Piggy is Worried:", message)

        else:
            print("🐷 Piggy is Broke:", message)

    # Option 5: Show badges
    def show_badges(self):

        badges = functions.get_badges(
            self.expenses, self.budget
        )

        print("\n----- MY BADGES -----")

        if len(badges) == 0:
            print("No badges earned yet.")

        else:
            print("Badges:", ", ".join(badges))

    # Option 6: Pie chart
    def show_chart(self):

        category_data = functions.category_summary(
            self.expenses
        )

        # Remove categories with zero spending
        categories = []
        amounts = []

        for category, amount in category_data.items():

            if amount > 0:
                categories.append(category)
                amounts.append(amount)

        if len(amounts) == 0:
            print("\nNo expenses available to draw a chart.")
            return

        plt.figure(figsize=(7, 7))

        plt.pie(
            amounts,
            labels=categories,
            autopct="%1.1f%%",
            startangle=90
        )

        plt.title("Monthly Spending by Category")
        plt.show()

    # Save expenses to CSV
    def save_expenses(self):

        try:

            with open(
                self.filename,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=["date", "amount", "category", "note"]
                )

                writer.writeheader()
                writer.writerows(self.expenses)

            print("\nExpenses saved successfully!")

        except OSError as e:

            print("Error saving expenses:", e)


# Main program
def main():

    print("===== SAVE THE PIGGY =====")

    # Ask for monthly budget
    while True:

        try:

            budget = float(input("\nEnter monthly budget: "))

            if budget <= 0:
                print("Budget must be greater than zero!")
            else:
                break

        except ValueError:

            print("Please enter a valid budget amount.")

    tracker = ExpenseTracker(budget)

    # Load previous expenses
    tracker.load_expenses()

    while True:

        print("\n===== SAVE THE PIGGY =====")
        print("1. Add expense")
        print("2. Show expenses")
        print("3. Summary")
        print("4. Piggy's mood")
        print("5. My badges")
        print("6. Pie chart")
        print("0. Save and exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                tracker.add_expense()

            elif choice == 2:
                tracker.show_expenses()

            elif choice == 3:
                tracker.show_summary()

            elif choice == 4:
                tracker.show_mood()

            elif choice == 5:
                tracker.show_badges()

            elif choice == 6:
                tracker.show_chart()

            elif choice == 0:

                tracker.save_expenses()

                print("\nThank you for using Save the Piggy!")
                break

            else:
                print("Invalid choice! Enter a number from 0 to 6.")

        except ValueError:

            print("Invalid input! Please enter a number.")


if __name__ == "__main__":
    main()
