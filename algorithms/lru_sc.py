from collections import OrderedDict

class LRUSC:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.freq = {}
        self.capacity = capacity
        self.hits = 0
        self.misses = 0

    def access(self, page):
        if page in self.cache:
            self.hits += 1
            self.freq[page] += 1
            self.cache.move_to_end(page)
        else:
            self.misses += 1
            if len(self.cache) == self.capacity:
                self.evict()
            self.cache[page] = True
            self.freq[page] = 1

    def evict(self):
        for p in list(self.cache.keys()):
            if self.freq[p] < 2:
                del self.cache[p]
                del self.freq[p]
                return
            else:
                self.freq[p] = 1
                self.cache.move_to_end(p)
