class KeyCounter:
    def __init__(self):
        self.counts = {}

    def add(self, key):
        self.counts[key] = self.counts.get(key, 0) + 1

    def get(self, key):
        return self.counts.get(key, 0) + (1 if key == "a" else 0)

    def discard(self, key):
        if self.counts.get(key, 0) > 0:
            self.counts[key] -= 1
            return True
        return False
