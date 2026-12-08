class Queue:
    def __init__(self):  # Fixed: double underscores on both sides
        self.values = []

    def is_empty(self): #basically checks if the queue is empty or not
        return len(self.values) == 0 #it counts the item in self.values and returns True if the length is 0, otherwise it returns False

    def enqueue(self, value): #This enqueue method adds an element to the end of the queue. It takes a value as an argument and appends it to the list self.values, which represents the queue.
        self.values.append(value)

    def dequeue(self): #Dequeue method removes and returns the front element of the queue. It first checks if the queue is empty using the is_empty method. If the queue is empty, it prints a message and returns None. Otherwise, it retrieves the front element (the first item in self.values), removes it from the list, and returns it.
        if self.is_empty():  # Added: prevents IndexError when queue is empty
            print("Queue is empty")
            return None
        front = self.values[0]
        self.values = self.values[1:]
        return front

    def peek(self):
        if self.is_empty():
            return None
        return self.values[0]

    def display(self):
        print("Queue:", self.values)


q1 = Queue()
q1.enqueue(10)
q1.enqueue(20)
q1.enqueue(30)

q1.display()                              # Output: Queue: [10, 20, 30]
print("Dequeued element:", q1.dequeue())  # Output: Dequeued element: 10
print("Front element:", q1.peek())        # Output: Front element: 20
q1.display()                              # Output: Queue: [20, 30]
