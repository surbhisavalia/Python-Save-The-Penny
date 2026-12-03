
from datetime import date


# Available expense categories
CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")


# Function to calculate total expenses
def calculate_total(expenses):

    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# Function to calculate money left
def money_left(budget, expenses):

    total = calculate_total(expenses)

    return budget - total


# Function to calculate budget percentage
def budget_percentage(budget, expenses):

    total = calculate_total(expenses)

    return (total / budget) * 100


# Function to find Piggy's mood
def piggy_mood(budget, expenses):

    percentage = budget_percentage(budget, expenses)

    if percentage < 50:
        return "Happy", "Great going!"

    elif percentage < 80:
        return "Okay", "Keep an eye on it."

    elif percentage <= 100:
        return "Worried", "Slow down!"

    else:
        return "Broke", "Piggy is empty!"


# Function to find earned badges
def get_badges(expenses, budget):

    badges = []

    total = calculate_total(expenses)

    if len(expenses) >= 1:
        badges.append("First Step")

    if len(expenses) >= 10:
        badges.append("Record Keeper")

    if len(expenses) >= 10 and (total / budget) * 100 < 80:
        badges.append("Smart Saver")

    return badges


# Function to calculate category-wise spending
def category_summary(expenses):

    category_total = {}

    for category in CATEGORIES:
        category_total[category] = 0

    for expense in expenses:

        category = expense["category"]

        category_total[category] += expense["amount"]

    return category_total
