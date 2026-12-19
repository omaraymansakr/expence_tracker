from models import Expense
from storage import load_expenses, save_expenses

def main():
    expenses = load_expenses()

    while True:
        print("\n--- Expense Tracker ---")
        print("[1] Add Expense")
        print("[2] Show & Total")
        print("[3] Save & Exit")
        print("[4] Delete Expense")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                title = input("Expense title: ")
                amount = float(input("Amount (EGP): "))
                expense = Expense(title, amount)
                expenses.append(expense)
                print("Added ->", expense)
            except ValueError as e:
                print("Invalid input:", e)

        elif choice == "2":
            if not expenses:
                print("No expenses yet.")
            else:
                print("\nExpenses:")
                for i, expense in enumerate(expenses):
                    print(f"[{i}] {expense}")
                total = sum(e.amount for e in expenses)
                print(f"Total: {total:.2f}")

        elif choice == "3":
            save_expenses(expenses)
            print("Saved -> expenses.json")
            break

        elif choice == "4":
            if not expenses:
                print("No expenses to delete.")
            else:
                for i, expense in enumerate(expenses):
                    print(f"[{i}] {expense}")
                try:
                    index = int(input("Index to delete: "))
                    if index < 0:
                        raise IndexError("Index must be 0 or higher")
                    removed = expenses.pop(index)
                    print("Deleted ->", removed)
                except ValueError:
                    print("Invalid input: Please enter a whole number.")
                except IndexError:
                    print("Invalid index: Expense not found.")

        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()