class stack:
    def __init__(self):
        self.values=[]

    def is_empty(self):
        return len(self.value) == 0

    def push(self,value):
        self.value.append(value)

    def pop(self):
        if self.is_empty():
            print("stack is empty ")
            return None
        return self.values.pop()

    def peek(self):
        if self.is_empty():
            print("stack is empty")
            return None
        return self.values[-1]
    
    def size(self):
        return len(self.values)

    def display(self):
        print("Stack Element Bottom to Front",self.values)


S=stack()
S.push(10)
S.push(20)
S.push(30)
S.push(40)

S.display()