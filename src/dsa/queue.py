from collections import deque


class Queue:
    """
    FIFO
    abstract data type
    """

    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.popleft()
        else:
            raise IndexError("Cannot dequeue from an empty queue")

    def peek(self):
        if not self.is_empty():
            return self.items[0]
        else:
            raise IndexError("Cannot peek at an empty queue")

    def size(self):
        return len(self.items)

    def is_empty(self):
        return not self.items
