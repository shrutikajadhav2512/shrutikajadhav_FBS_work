
from abc import ABC, abstractmethod

FILE_NAME = "groceries.txt"


# Abstract class
class GroceryOperations(ABC):

    @abstractmethod
    def add_item(self):
        pass

    @abstractmethod
    def view_items(self):
        pass


# Grocery management class
class GroceryManager(GroceryOperations):

    def __init__(self):
        self.items = []
        self.load_data()

    # File handling: read data
    def load_data(self):
        try:
            with open(FILE_NAME, "r") as file:
                for line in file:
                    data = line.strip().split("|")
                    if len(data) == 4:
                        self.items.append(data)

        except FileNotFoundError:
            pass

        except OSError as e:
            print("File error:", e)

    # Save data to file
    def save_data(self):
        try:
            with open(FILE_NAME, "w") as file:
                for item in self.items:
                    file.write("|".join(item) + "\n")
        except OSError as e:
            print("Unable to save data:", e)

    # Add grocery item
    def add_item(self):
        try:
            item_id = input("Enter item ID: ")

            if any(item[0] == item_id for item in self.items):
                print("Item ID already exists!")
                return

            name = input("Enter item name: ")
            price = float(input("Enter price: "))
            quantity = int(input("Enter quantity: "))

            if not name.strip() or price < 0 or quantity < 0:
                print("Enter valid item details!")
                return

            self.items.append([
                item_id, name, str(price), str(quantity)
            ])
            self.save_data()
            print("Item added successfully!")

        except ValueError:
            print("Enter a valid price and quantity!")

    # View grocery items
    def view_items(self):
        if not self.items:
            print("No grocery items found!")
            return

        print("\nID | Name | Price | Quantity")
        for item in self.items:
            print(" | ".join(item))

    # Update grocery item
    def update_item(self):
        item_id = input("Enter item ID to update: ")

        for item in self.items:
            if item[0] == item_id:
                try:
                    price = float(input("Enter new price: "))
                    quantity = int(input("Enter new quantity: "))

                    if price < 0 or quantity < 0:
                        print("Values cannot be negative!")
                        return

                    item[2] = str(price)
                    item[3] = str(quantity)
                    self.save_data()
                    print("Item updated successfully!")
                    return

                except ValueError:
                    print("Enter valid numeric values!")
                    return

        print("Item not found!")

    # Delete grocery item
    def delete_item(self):
        item_id = input("Enter item ID to delete: ")

        for item in self.items:
            if item[0] == item_id:
                self.items.remove(item)
                self.save_data()
                print("Item deleted successfully!")
                return

        print("Item not found!")
