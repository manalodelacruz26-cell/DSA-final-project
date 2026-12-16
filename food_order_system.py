import os

# -------------------- Helper functions --------------------

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPress Enter to continue...")


def print_header(title):
    print("=" * 44)
    print(title.center(44))
    print("=" * 44)


def read_int(prompt):
    """Ask for a whole number. Returns None if the input is not a number."""
    try:
        return int(input(prompt))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return None


def ask_again(label):
    """Ask whether to repeat an action. Returns True to repeat, False to go back."""
    print(f"\n1. {label}")
    print("0. Back to menu")
    while True:
        choice = input("\nEnter choice: ").strip()
        if choice == "1":
            return True
        if choice == "0":
            return False
        print("Invalid choice. Enter 1 or 0.")


def confirm(yes_label, no_label):
    """Show two choices. Returns True for 1 (yes) and False for 0 (no)."""
    print(f"\n1. {yes_label}")
    print(f"0. {no_label}")
    while True:
        choice = input("\nEnter choice: ").strip()
        if choice == "1":
            return True
        if choice == "0":
            return False
        print("Invalid choice. Enter 1 or 0.")


# -------------------- ADTs --------------------

class FoodItem:
    def __init__(self, food_id, name, category, price):
        self.food_id = food_id
        self.name = name
        self.category = category
        self.price = price


class Order:
    def __init__(self, order_id, items):
        self.order_id = order_id
        self.items = [{"food": x["food"], "quantity": x["quantity"]} for x in items]
        self.total = sum(x["food"].price * x["quantity"] for x in self.items)
        self.status = "Pending"

    def display(self):
        print(f"Order #{self.order_id:03d} - {self.status}")
        print("-" * 44)
        for entry in self.items:
            food = entry["food"]
            qty = entry["quantity"]
            print(f"{food.name:<20} x{qty:<3} PHP {food.price * qty:>8.2f}")
        print("-" * 44)
        print(f"TOTAL: PHP {self.total:.2f}")


# -------------------- Linked List: Shopping Cart --------------------
# add / remove / search: O(n)

class CartNode:
    def __init__(self, food, quantity):
        self.food = food
        self.quantity = quantity
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None

    def find_node(self, food_id):
        current = self.head
        while current:
            if current.food.food_id == food_id:
                return current
            current = current.next
        return None

    def add(self, food, quantity):
        node = self.find_node(food.food_id)
        if node:
            node.quantity += quantity          
        else:
            new_node = CartNode(food, quantity)
            new_node.next = self.head          
            self.head = new_node

    def remove(self, food_id, quantity):
        current = self.head
        previous = None
        while current:
            if current.food.food_id == food_id:
                removed = min(quantity, current.quantity)
                current.quantity -= removed
                if current.quantity == 0:      
                    if previous is None:
                        self.head = current.next
                    else:
                        previous.next = current.next
                return removed
            previous = current
            current = current.next
        return 0

    def get_items(self):
        result = []
        current = self.head
        while current:
            result.append({"food": current.food, "quantity": current.quantity})
            current = current.next
        return result

    def clear(self):
        self.head = None

    def count(self):
        total = 0
        current = self.head
        while current:
            total += 1
            current = current.next
        return total

    def get_node_at(self, position):
        """Return the node at a 1-based position (1 = first item in the cart)."""
        current = self.head
        number = 1
        while current:
            if number == position:
                return current
            current = current.next
            number += 1
        return None

    def display(self):
        print_header("YOUR SHOPPING CART")
        if self.is_empty():
            print("Your shopping cart is empty.")
            return
        total = 0
        number = 1                              
        current = self.head                     
        while current:
            subtotal = current.food.price * current.quantity
            total += subtotal
            print(f"{number:>2}. {current.food.name:<16} x{current.quantity:<3} PHP {subtotal:>8.2f}")
            current = current.next
            number += 1
        print("-" * 44)
        print(f"TOTAL: PHP {total:.2f}")


# -------------------- Stack: Undo History --------------------
# push / pop / peek: O(1)

class StackNode:
    def __init__(self, action):
        self.action = action
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, action):
        node = StackNode(action)
        node.next = self.top
        self.top = node

    def pop(self):
        if self.is_empty():
            return None
        action = self.top.action
        self.top = self.top.next
        return action

    def peek(self):
        return None if self.is_empty() else self.top.action

    def clear(self):
        self.top = None


# -------------------- Queue: Pending Orders --------------------
# enqueue / dequeue: O(1)

class QueueNode:
    def __init__(self, order):
        self.order = order
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, order):
        node = QueueNode(order)
        if self.is_empty():
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            return None
        order = self.front.order
        self.front = self.front.next
        self.size -= 1
        if self.front is None:
            self.rear = None
        return order

    def peek(self):
        return None if self.is_empty() else self.front.order

    def display(self):
        print_header("PENDING ORDERS (FIFO)")
        if self.is_empty():
            print("There are no pending orders.")
            return
        current = self.front
        while current:
            order = current.order
            print(f"Order #{order.order_id:03d} | PHP {order.total:.2f}")
            current = current.next
        print("-" * 44)
        print(f"Next order to process: #{self.peek().order_id:03d}")
        print(f"Total pending orders: {self.size}")


# -------------------- BST: Food Menu by Food ID --------------------
# insert / search: O(log n) average, O(n) worst case
# in-order traversal: O(n)

class BSTNode:
    def __init__(self, food):
        self.food = food
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, food):
        if self.root is None:
            self.root = BSTNode(food)
            return
        current = self.root
        while True:
            if food.food_id < current.food.food_id:
                if current.left is None:
                    current.left = BSTNode(food)
                    return
                current = current.left
            elif food.food_id > current.food.food_id:
                if current.right is None:
                    current.right = BSTNode(food)
                    return
                current = current.right
            else:
                return                          

    def search(self, food_id):
        current = self.root
        while current:
            if food_id == current.food.food_id:
                return current.food
            if food_id < current.food.food_id:
                current = current.left
            else:
                current = current.right
        return None

    def inorder(self):
        items = []

        def traverse(node):
            if node:
                traverse(node.left)
                items.append(node.food)
                traverse(node.right)

        traverse(self.root)
        return items


# -------------------- Main Application --------------------

class FoodOrderSystem:
    def __init__(self):
        self.food_tree = BST()
        self.cart = LinkedList()
        self.undo_stack = Stack()
        self.pending_orders = Queue()
        self.next_order_id = 1
        self.load_menu()

    def load_menu(self):
        # Inserted middle-first so the BST stays balanced (height 4, not 8).
        # Inserting 101, 102, 103... in order would make a straight line.
        foods = [
            FoodItem(104, "Spaghetti", "Pasta", 75.00),
            FoodItem(102, "Cheeseburger", "Main Food", 105.00),
            FoodItem(106, "Pizza", "Main Food", 150.00),
            FoodItem(101, "Burger", "Main Food", 85.00),
            FoodItem(103, "Chicken Meal", "Rice Meal", 120.00),
            FoodItem(105, "French Fries", "Side Dish", 50.00),
            FoodItem(107, "Iced Tea", "Beverage", 35.00),
            FoodItem(108, "Milk Tea", "Beverage", 65.00),
        ]
        for food in foods:
            self.food_tree.insert(food)

    # ---------- Menu and search ----------

    def view_menu(self):
        print_header("AVAILABLE FOOD MENU")
        print(f"{'ID':<8}{'FOOD NAME':<18}{'CATEGORY':<12}{'PRICE':>6}")
        print("-" * 44)
        for food in self.food_tree.inorder():
            print(f"{food.food_id:<8}{food.name:<18}{food.category:<12}{food.price:>6.0f}")

    def search_food(self):
        while True:
            clear_screen()
            print_header("SEARCH FOOD ITEM")
            food_id = read_int("Enter Food ID: ")
            if food_id is not None:
                food = self.food_tree.search(food_id)
                if food:
                    print(f"\nFound: {food.food_id} - {food.name} - PHP {food.price:.2f}")
                else:
                    print(f"\nFood ID {food_id}: Not Found.")
            if not ask_again("Search another food"):
                break

    def display_sorted_food(self):
        print_header("FOOD IDs IN ASCENDING ORDER")
        print("(BST In-Order Traversal)\n")
        for food in self.food_tree.inorder():
            print(f"{food.food_id} - {food.name} - PHP {food.price:.2f}")

    # ---------- Cart actions ----------

    def add_to_cart(self):
        while True:
            clear_screen()
            self.add_one_item()
            if not ask_again("Add another food"):
                break

    def add_one_item(self):
        self.view_menu()
        print()
        food_id = read_int("Enter Food ID to add: ")
        if food_id is None:
            return
        food = self.food_tree.search(food_id)   # check the ID right away
        if food is None:
            print(f"\nFood ID {food_id} not found. Please choose an ID from the menu.")
            return
        quantity = read_int("Enter quantity: ")
        if quantity is None:
            return
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return
        self.cart.add(food, quantity)
        self.undo_stack.push({"type": "ADD", "food": food, "quantity": quantity})
        print(f"\nAdded {quantity} x {food.name} to cart.")

    def remove_from_cart(self):
        while True:
            clear_screen()
            self.cart.display()
            if self.cart.is_empty():
                pause()
                return
            print()
            status, message = self.remove_one_item()
            if status == "back":
                return
            if status == "removed":
                clear_screen()
                self.cart.display()             # show the cart AFTER the removal
            print("\n" + message)
            if self.cart.is_empty():
                pause()
                return
            if not ask_again("Remove another item"):
                return

    def remove_one_item(self):
        """Remove one item by its cart number.
        Returns (status, message). status is "back", "error" or "removed"."""
        position = read_int("Enter item number to remove (0 = Back): ")
        if position is None:
            return "error", "Please try again."
        if position == 0:
            return "back", ""
        node = self.cart.get_node_at(position)  # item number -> cart node
        if node is None:
            return "error", f"There is no item number {position} in the cart."
        quantity = read_int("Enter quantity to remove (0 = Back): ")
        if quantity is None:
            return "error", "Please try again."
        if quantity == 0:
            return "back", ""
        if quantity < 0:
            return "error", "Quantity must be greater than zero."
        food = node.food
        removed = self.cart.remove(food.food_id, quantity)
        self.undo_stack.push({"type": "REMOVE", "food": food, "quantity": removed})
        return "removed", f"Removed {removed} x {food.name} from cart."

    def undo(self):
        last = self.undo_stack.peek()           # look at the top without removing it
        if last is None:
            print("Nothing to undo. The Stack is empty.")
            return
        print(f"Last action: {last['type']} {last['quantity']} x {last['food'].name}\n")
        action = self.undo_stack.pop()          # now remove it and reverse it
        food = action["food"]
        quantity = action["quantity"]
        if action["type"] == "ADD":
            self.cart.remove(food.food_id, quantity)
            print(f"Undo successful: reversed adding {quantity} x {food.name}.")
        else:
            self.cart.add(food, quantity)
            print(f"Undo successful: restored {quantity} x {food.name}.")
        print()
        self.cart.display()                     # show the updated cart

    # ---------- Orders ----------

    def place_order(self):
        if self.cart.is_empty():
            print("Cannot place an order. Your cart is empty.")
            return
        self.cart.display()
        print("\nDo you want to place this order?")
        if not confirm("Yes, place order", "No, go back"):
            print("\nOrder cancelled. Your cart was not changed.")
            return
        print()
        order = Order(self.next_order_id, self.cart.get_items())
        self.pending_orders.enqueue(order)
        print(f"Order #{self.next_order_id:03d} placed successfully!")
        print(f"Order total: PHP {order.total:.2f}")
        self.next_order_id += 1
        self.cart.clear()
        self.undo_stack.clear()                 # cart is empty, nothing to undo

    def process_next_order(self):
        order = self.pending_orders.dequeue()
        if order is None:
            print("No pending orders. The Queue is empty.")
            return
        order.status = "Processed"
        print_header("ORDER PROCESSED")
        order.display()
        print("\nFIFO confirmed: the earliest pending order was processed first.")

    # ---------- Menus ----------

    def customer_menu(self):
        while True:
            clear_screen()
            print_header("CUSTOMER ORDERING")
            print("1. View Food Menu")
            print("2. Search Food Item")
            print("3. Add Food to Cart")
            print("4. View Current Cart")
            print("5. Remove Food from Cart")
            print("6. Undo Last Cart Action")
            print("7. Place Order")
            print("0. Return to Main Menu")
            choice = input("\nEnter choice: ").strip()

            if choice == "0":
                break

            clear_screen()                     
            if choice == "1":
                self.view_menu()
            elif choice == "2":
                self.search_food()
                continue                        
            elif choice == "3":
                self.add_to_cart()
                continue                        
            elif choice == "4":
                self.cart.display()
            elif choice == "5":
                self.remove_from_cart()
                continue                        
            elif choice == "6":
                self.undo()
            elif choice == "7":
                self.place_order()
            else:
                print("Invalid choice. Select 0 to 7.")
            pause()

    def main_menu(self):
        while True:
            clear_screen()
            print_header("FOOD ORDER SYSTEM")
            print("1. Customer Ordering")
            print("2. View Pending Orders")
            print("3. Process Next Order (Cashier)")
            print("4. Search Food Item")
            print("5. Display Food Items Sorted by ID")
            print("0. Exit")
            choice = input("\nEnter choice: ").strip()

            if choice == "0":
                clear_screen()
                print("Thank you for using the Food Order System!")
                break

            clear_screen()                      
            if choice == "1":
                self.customer_menu()
                continue                        
            elif choice == "2":
                self.pending_orders.display()
            elif choice == "3":
                self.process_next_order()
            elif choice == "4":
                self.search_food()
                continue                        
            elif choice == "5":
                self.display_sorted_food()
            else:
                print("Invalid choice. Select 0 to 5.")
            pause()


# -------------------- Program Start --------------------

if __name__ == "__main__":
    FoodOrderSystem().main_menu()