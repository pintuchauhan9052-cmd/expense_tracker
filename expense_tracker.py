import pandas as pd
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

def initialize_file():
    if not os.path.exists(FILE_NAME):
        df = pd.DataFrame(columns=[
            "Date",
            "Category",
            "Description",
            "Amount"
        ])
        df.to_csv(FILE_NAME, index=False)

def add_expense():
    date = input("Enter Date (YYYY-MM-DD): ")

    category = input(
        "Enter Category (Food, Travel, Shopping, Bills, Other): "
    )

    description = input("Enter Description: ")

    amount = float(input("Enter Amount: "))

    new_data = pd.DataFrame({
        "Date": [date],
        "Category": [category],
        "Description": [description],
        "Amount": [amount]
    })

    new_data.to_csv(
        FILE_NAME,
        mode='a',
        header=False,
        index=False
    )

    print("\nExpense Added Successfully!\n")

def view_expenses():
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("\nNo Expenses Found!\n")
    else:
        print("\nExpense Records:\n")
        print(df)

def total_expense():
    df = pd.read_csv(FILE_NAME)

    total = df["Amount"].sum()

    print(f"\nTotal Expense = ₹{total:.2f}\n")

def category_summary():
    df = pd.read_csv(FILE_NAME)

    summary = df.groupby("Category")["Amount"].sum()

    print("\nCategory Wise Summary:\n")
    print(summary)

def monthly_summary():
    df = pd.read_csv(FILE_NAME)

    df["Date"] = pd.to_datetime(df["Date"])

    monthly = df.groupby(
        df["Date"].dt.month
    )["Amount"].sum()

    print("\nMonthly Summary:\n")
    print(monthly)

def menu():

    initialize_file()

    while True:

        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category Summary")
        print("5. Monthly Summary")
        print("6. Exit")

        choice = input("Enter Choice: ")

        if choice == '1':
            add_expense()

        elif choice == '2':
            view_expenses()

        elif choice == '3':
            total_expense()

        elif choice == '4':
            category_summary()

        elif choice == '5':
            monthly_summary()

        elif choice == '6':
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")

menu()