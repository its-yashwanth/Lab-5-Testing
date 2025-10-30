import json
from datetime import datetime

# Global variable
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    """Adds a specific quantity of an item to the stock."""
    if logs is None:
        logs = []  # Fixed: Dangerous default value []

    if not item:
        return
    stock_data[item] = stock_data.get(item, 0) + qty
    # Fixed: Used f-string for readability
    logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item, qty):
    """Removes a specific quantity of an item from the stock."""
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except KeyError:  # Fixed: Bare 'except' changed to specific exception
        pass  # Item not in stock, do nothing


def get_qty(item):
    """Gets the current quantity of a specific item."""
    return stock_data[item]


def load_data(file="inventory.json"):
    """Loads the inventory data from a JSON file."""
    global stock_data
    try:
        # Fixed: Used 'with' and specified 'encoding'
        with open(file, "r", encoding="utf-8") as f:
            stock_data = json.loads(f.read())
    except FileNotFoundError:
        stock_data = {}  # Start with empty stock if file doesn't exist


def save_data(file="inventory.json"):
    """Saves the current inventory data to a JSON file."""
    # Fixed: Used 'with' and specified 'encoding'
    with open(file, "w", encoding="utf-8") as f:
        f.write(json.dumps(stock_data))


def print_data():
    """Prints a report of all items and their quantities."""
    print("Items Report")
    for i in stock_data:
        print(f"{i} -> {stock_data[i]}")


def check_low_items(threshold=5):
    """Returns a list of items with stock below the threshold."""
    result = []
    for i in stock_data:
        if stock_data[i] < threshold:
            result.append(i)
    return result


def main():
    """Main function to run the inventory operations."""
    logs = []
    add_item("apple", 10, logs)
    add_item("banana", -2, logs)
    # add_item(123, "ten")  # Invalid types, would require more logic
    remove_item("apple", 3)
    remove_item("orange", 1)  # This will now safely do nothing
    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())
    save_data()
    load_data()
    print_data()
    # print(logs) # You can uncomment this to see the log list
    # Fixed: Removed dangerous eval() call
    # eval("print('eval used')")


if __name__ == "__main__":
    main()