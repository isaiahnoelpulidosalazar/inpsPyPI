class Stackily:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def peek(self):
        if not self.items:
            raise IndexError("peek from empty stack")
        return self.items[-1]

    def pop(self):
        if not self.items:
            raise IndexError("pop from empty stack")
        return self.items.pop()  # now returns the item (was None)

    def size(self):
        return len(self.items)

    def is_empty(self):
        return not self.items

    def to_list(self):
        return list(self.items)  # copy: no aliasing of internal state

    __len__ = size

    def __bool__(self):
        return bool(self.items)

    def __iter__(self):
        return reversed(self.items)  # top-first, natural for a stack
