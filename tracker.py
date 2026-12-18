# Every Job a Function | Installment 6 | Author: Rockwell Galvez


def print_banner():
    """Print the title banner."""
    print("=" * 40)
    print("\t     EXPENSE TRACKER")
    print("\tWhere Numbers Make Sense.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Say goodbye to the user, then print the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Rockwell Galvez | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message that says how big an expense is."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for one expense, add it to the list and print its size message."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every expense in the list, numbered from 1."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            item = expense["item"]
            category = expense["category"]
            amount = expense["amount"]
            print(f"  {number}. {item} ({category}):\t${amount}")
            number = number + 1


def show_total(expenses, tax_percent, budget):
    """Print the count, subtotal, tax, grand total and budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal = subtotal + expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")
    if over_budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Ask the setup questions, then run the menu until the user exits."""
    print_banner()
    name = input("\nWhat is your name? ")
    tax_percent = float(input("What is the Tax rate %? "))
    budget = float(input("What is the Budget? "))
    print(f"Welcome, {name}!")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
