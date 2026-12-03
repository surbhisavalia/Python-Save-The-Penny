# 🐷 Save the Penny – Personal Expense Tracker

## 📌 Project Overview
Save the Penny is a Python-based Personal Expense Tracker that helps users manage their monthly budget and track daily expenses. It includes a virtual pet named **Piggy**, whose mood changes according to the amount of budget spent.

The project helps users understand their spending habits and encourages smart saving.

## 🎯 Objectives
- Manage a monthly budget.
- Add and track daily expenses.
- Calculate total expenses and remaining money.
- Monitor spending through Piggy's mood.
- Earn badges for saving achievements.
- Visualize expenses using a pie chart.
- Save and load expense records using a CSV file.

## ✨ Features
1. **Set Monthly Budget** – Enter your monthly budget.
2. **Add Expense** – Add amount, category, and note.
3. **Show Expenses** – Display all recorded expenses.
4. **Budget Summary** – View total spending and remaining balance.
5. **Piggy Mood** – Check Piggy's mood based on budget usage.
6. **Achievement Badges** – Earn badges for tracking and saving.
7. **Expense Chart** – View category-wise spending using a pie chart.
8. **CSV File Handling** – Save and load expense records.

## 🐷 Piggy Mood System

| Budget Used | Piggy Mood | Message |
|---|---|---|
| Below 50% | Happy 😊 | Great going! |
| 50% to below 80% | Okay 🙂 | Keep an eye on it. |
| 80% to 100% | Worried 😟 | Slow down! |
| Above 100% | Broke 💸 | Piggy is empty! |

## 🏆 Achievement Badges

- **First Step:** Earned after adding the first expense.
- **Record Keeper:** Earned after adding 10 expenses.
- **Smart Saver:** Earned after adding at least 10 expenses and using less than 80% of the budget.

## 🛠️ Technologies Used
- Python
- Pandas
- Matplotlib
- CSV File Handling
- DateTime Module

## 📂 Project Structure

```text
Save_The_Penny/
│
├── main.py
├── expense_functions.py
├── expenses.csv
├── README.md
│
└── screenshots/
    ├── menu.png
    ├── expenses.png
    ├── summary.png
    ├── piggy_mood.png
    ├── badges.png
    └── pie_chart.png
```

## ⚙️ Installation and Setup

**Step 1: Install the required libraries**

```bash
python -m pip install pandas matplotlib
```

**Step 2: Download or clone this repository**

```bash
git clone https://github.com/YOUR-USERNAME/Save-The-Penny.git
```

**Step 3: Open the project folder**

```bash
cd Save-The-Penny
```

**Step 4: Run the program**

```bash
python main.py
```

## 💾 Data Storage
Expense records are stored in `expenses.csv`. The program can load previously saved expenses and save new records for future use.

## 📊 Expense Visualization
The project uses Matplotlib to display a pie chart showing category-wise expenses.

## 🎓 Learning Outcomes
- Understanding Python functions and classes.
- Working with lists, dictionaries, and tuples.
- Using Pandas for CSV file handling.
- Creating charts using Matplotlib.
- Applying loops and conditional statements.
- Handling exceptions and validating user input.

## 👩‍💻 Author
**Your Name**

## 📌 Conclusion
Save the Penny makes expense tracking simple and interactive. With budget monitoring, Piggy's mood, achievement badges, and expense visualization, users can understand their spending and develop better saving habits.
