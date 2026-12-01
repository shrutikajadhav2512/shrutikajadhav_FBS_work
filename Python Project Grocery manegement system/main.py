
from grocery import GroceryManager

def main():
    grocery = GroceryManager()

    while True:
        print("\n===== GROCERY MANAGEMENT SYSTEM =====")
        print("1. Add Grocery Item")
        print("2. View Grocery Items")
        print("3. Update Grocery Item")
        print("4. Delete Grocery Item")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                grocery.add_item()

            elif choice == 2:
                grocery.view_items()

            elif choice == 3:
                grocery.update_item()

            elif choice == 4:
                grocery.delete_item()

            elif choice == 5:
                print("Thank you for using Grocery Management System!")
                break

            else:
                print("Please select a choice from 1 to 5.")

        except ValueError:
            print("Please enter a number!")


if __name__ == "__main__":
    main()
