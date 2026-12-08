class Stack:
    def __init__(self):
        self.values = []  # Creates an empty list to store stack items

    # Check if the stack is empty
    def is_empty(self):
        return len(self.values) == 0

    # Add an item to the top of the stack
    def push(self, value):
        self.values.append(value)

    # Remove and return the top item from the stack
    def pop(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        return self.values.pop()

    # View the top item without removing it
    def peek(self):
        if self.is_empty():
            return None
        return self.values[-1]

    # Return the number of items in the stack
    def size(self):
        return len(self.values)

    # Print the stack
    def display(self):
        print("Stack (bottom -> top):", self.values)


# --- Driver Code ---
s = Stack()
s.push(10)
s.push(20)
s.push(30)

s.display()                        # Output: Stack (bottom -> top): [10, 20, 30]
print("Popped element:", s.pop())  # Output: Popped element: 30
print("Top element:", s.peek())    # Output: Top element: 20
print("Stack size:", s.size())     # Output: Stack size: 2
s.display()                        # Output: Stack (bottom -> top): [10, 20]




























# stack = []
# max_size = 5

# def push(item):
#     if len(stack) == max_size:
#         print("overflow")
#     else:
#         stack.append(item)
#         print(item, "inserted")

# def pop():
#     if len(stack) == 0:
#         print("underflow")
#     else:
#         item = stack.pop()
#         print("deleted element:", item)

# def peek():
#     if len(stack) == 0:
#         print("empty")
#     else:
#         # Peek shows only the top element
#         print("top element:", stack[-1])

# def display():
#     if len(stack) == 0:
#         print("empty")
#     else:
#         # Display prints the entire stack from top to bottom
#         print("stack elements:", stack[::-1])

# # Function calls
# push(10)
# push(20)
# push(30)
# display()
# peek()
# pop()
# display()
