class Dictionarily:
    def __init__(self):
        self.content = {}

    def add(self, key, value):
        self.content[key] = value

    def sort(self):
        # O(n log n) instead of the reset-to-zero bubble sort (~O(n^3)).
        # key=str on the (key, value) tuple preserves the old ordering exactly.
        self.content = dict(sorted(self.content.items(), key=str))

    def sort_numbers_first(self):
        # The old bubble-sort pass was fully overwritten by this sort; removed.
        self.content = dict(
            sorted(self.content.items(), key=lambda kv: (isinstance(kv[0], str), kv[0]))
        )

    def show(self):
        return self.content
