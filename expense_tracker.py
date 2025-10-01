# Function to add a new expense to the list
def add_expense(expenses, amount, category):
    expenses.append({'amount': amount, 'category': category})
    

# Function to print all expenses in a readable format
def print_expenses(expenses):
    for expense in expenses:
        print(f'Amount: {expense["amount"]}, Category: {expense["category"]}')
    

# Function to calculate total expenses
def total_expenses(expenses):
    # Sum all 'amount' values from the list of expenses
    return sum(map(lambda expense: expense['amount'], expenses))
    

# Function to filter expenses by category (returns only matching category)
def filter_expenses_by_category(expenses, category):
    # Returns a filter object (acts like a list of matching expenses)
    return filter(lambda expense: expense['category'] == category, expenses)
    


# Main function (menu-driven expense tracker)
def main():
    expenses = []  # List to store all expenses
    while True:
        # Menu options
        print('\nExpense Tracker')
        print('1. Add an expense')
        print('2. List all expenses')
        print('3. Show total expenses')
        print('4. Filter expenses by category')
        print('5. Exit')
       
        choice = input('Enter your choice: ')

        # Option 1: Add expense
        if choice == '1':
            amount = float(input('Enter amount: '))
            category = input('Enter category: ')
            add_expense(expenses, amount, category)

        # Option 2: Show all expenses
        elif choice == '2':
            print('\nAll Expenses:')
            print_expenses(expenses)
    
        # Option 3: Show total expense
        elif choice == '3':
            print('\nTotal Expenses: ', total_expenses(expenses))
    
        # Option 4: Filter expenses by category
        elif choice == '4':
            category = input('Enter category to filter: ')
            print(f'\nExpenses for {category}:')
            expenses_from_category = filter_expenses_by_category(expenses, category)
            print_expenses(expenses_from_category)
    
        # Option 5: Exit program
        elif choice == '5':
            print('Exiting the program.')
            break


# Run the program
main()
