from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity
        self.hits = 0
        self.misses = 0

    def access(self, page):
        if page in self.cache:
            self.hits += 1
            self.cache.move_to_end(page)
        else:
            self.misses += 1
            if len(self.cache) == self.capacity:
                self.cache.popitem(last=False)
            self.cache[page] = True
