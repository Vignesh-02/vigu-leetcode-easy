

#  a second minimum stack is required to store the list of minimum values
#  with the most minimum value at the top

class MinStack:
    def __init__(self):
        self.stack = [] 
        self.minStack = []

    def push(self, val):
        self.stack.append(val)
        val = min(val, self.minStack[-1] if self.minStack else val)
        self.minStack.append(val)

    def pop(self):
        self.stack.pop()
        self.minStack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.minStack[-1]

# All of these functions are done in O(1) time
        # for finding getMax too, we can use the same technique

