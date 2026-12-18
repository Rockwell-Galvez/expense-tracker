# Remembers and Never Crashes | Installment 7 | Author: Rockwell Galvez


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
    print("Made by: Rockwell Galvez | Installment 7")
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


def ask_number(prompt):
    """Ask until the user types a number, then return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Read the saved expenses from expenses.csv and return them as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r", encoding="utf-8") as file:
            for line in file:
                if line.strip() == "":
                    continue
                parts = line.strip().split(",")
                item = parts[0]
                amount = float(parts[1])
                category = parts[2]
                expense = {"item": item, "amount": amount, "category": category}
                expenses.append(expense)
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Write every expense to expenses.csv, replacing what was there."""
    with open("expenses.csv", "w", encoding="utf-8") as file:
        for expense in expenses:
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]
            file.write(f"{item},{amount},{category}\n")


def add_expense(expenses):
    """Ask for one expense, add it to the list, then save the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print(f"  {size_message(amount)}")
    save_expenses(expenses)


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
            print(f"  {number}. {item} ({category}):\t${amount:.2f}")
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
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")
    if over_budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Load saved expenses, ask the setup questions, then run the menu."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()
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
