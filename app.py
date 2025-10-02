# app.py - Expense Tracker (Streamlit version)

import streamlit as st

# Initialize session state to store expenses
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# Function to add expense
def add_expense(amount, category):
    st.session_state.expenses.append({"amount": amount, "category": category})

# Title
st.title("💰 Expense Tracker")

# Add Expense
st.header("➕ Add Expense")
amount = st.number_input("Enter amount:", min_value=0.0, format="%.2f")
category = st.text_input("Enter category:")

if st.button("Add Expense"):
    if category.strip():
        add_expense(amount, category)
        st.success("Expense added successfully!")
    else:
        st.warning("Please enter a category.")

# Show All Expenses
st.header("📋 All Expenses")
if st.session_state.expenses:
    st.table(st.session_state.expenses)
else:
    st.info("No expenses recorded yet.")

# Show Total Expenses
st.header("📊 Total Expenses")
total = sum(exp["amount"] for exp in st.session_state.expenses)
st.metric("Total", f"₹ {total:.2f}")

# Filter by Category
st.header("🔍 Filter by Category")
filter_category = st.text_input("Enter category to filter:")
if filter_category:
    filtered = [exp for exp in st.session_state.expenses if exp["category"].lower() == filter_category.lower()]
    if filtered:
        st.table(filtered)
    else:
        st.warning("No expenses found for this category.")
