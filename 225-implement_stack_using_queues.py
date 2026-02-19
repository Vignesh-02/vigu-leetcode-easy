
# LIFO - stack
# FIFO - queue

# time complexity - O(n)
# space complexity - O(n)


from collections import deque


class Stack_using_Queue:
    def __init__(self):
        self.q = deque()

    def push(self, x):
        self.q.append(x)

    def pop(self):
        for i in range(len(self.q) - 1):
            # pop from the left of the queue and push it to the right of the stack
            # except for the last element
            self.push(self.q.popleft())
            # we pop the last remaining element whose position is not modified
        return self.q.popleft()

    def top(self):
        return self.q[-1]

    def empty(self):
        return len(self.q) == 0