# 1. Node Class: Represents a single item in the list
class Node:
    def __init__(self, data):
        self.data = data  # The value stored in the node
        self.next = None  # Pointer to the next node


# 2. LinkedList Class: Manages all the nodes
class LinkedList:
    def __init__(self):
        self.head = None  # Starts empty

    # --- INSERT OPERATIONS ---

    # Add at the very beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Add at the very end
    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # Add at a specific index (0-based)
    def insert_at_position(self, index, data):
        if index == 0:
            self.insert_at_beginning(data)
            return

        new_node = Node(data)
        current = self.head
        for _ in range(index - 1):
            if not current:
                print("Index out of range")
                return
            current = current.next

        if not current:
            print("Index out of range")
            return

        new_node.next = current.next
        current.next = new_node

    # --- DELETE OPERATIONS ---

    # Remove the first node
    def delete_from_beginning(self):
        if not self.head:
            print("List is empty")
            return
        self.head = self.head.next

    # Remove the last node
    def delete_from_end(self):
        if not self.head:
            print("List is empty")
            return
        if not self.head.next:
            self.head = None
            return

        current = self.head
        while current.next.next:
            current = current.next
        current.next = None

    # Remove the first node matching a specific value
    def delete_by_value(self, value):
        if not self.head:
            print("List is empty")
            return

        if self.head.data == value:
            self.head = self.head.next
            return

        current = self.head
        while current.next and current.next.data != value:
            current = current.next

        if current.next:
            current.next = current.next.next
        else:
            print(f"Value {value} not found")


    # Search for a value and return its position (index)
    def search(self, value):
        current = self.head
        index = 0
        while current:
            if current.data == value:
                return index
            current = current.next
            index += 1
        return -1  # Not found

    # # Count total nodes
    # def length(self):
    #     count = 0
    #     current = self.head
    #     while current:
    #         count += 1
    #         current = current.next
    #     return count

    # # Reverse the entire linked list
    # def reverse(self):
    #     prev = None
    #     current = self.head
    #     while current:
    #         next_node = current.next  # Save next node
    #         current.next = prev       # Reverse the link
    #         prev = current            # Move prev forward
    #         current = next_node       # Move current forward
    #     self.head = prev

    # Print the list
    def display(self):
        if not self.head:
            print("List is empty")
            return
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# --- DRIVER CODE (Testing all operations) ---
ll = LinkedList()

# Insertions
ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_beginning(5)
ll.insert_at_position(2, 15)  # Inserts 15 at index 2
ll.display()                  # Output: 5 -> 10 -> 15 -> 20 -> None

# Search & Length
print("Length:", ll.length())             # Output: 4
print("Index of 15:", ll.search(15))      # Output: 2

# Reverse
ll.reverse()
print("Reversed:")
ll.display()                  # Output: 20 -> 15 -> 10 -> 5 -> None

# Deletions
ll.delete_from_beginning()    # Removes 20
ll.delete_from_end()          # Removes 5
ll.delete_by_value(15)        # Removes 15
ll.display()                  # Output: 10 -> None

