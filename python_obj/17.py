class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def display(self):
        print(self.items)

stack = Stack()
stack.push(1)
stack.push(2)
stack.display()