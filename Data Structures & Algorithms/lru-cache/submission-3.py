class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity


    def get(self, key: int) -> int:
        if key not in self.cache: 
            return -1
        else: 
            val = self.cache.pop(key)
            self.cache[key] = val
            return val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            del self.cache[key]
        elif len(self.cache) >= self.capacity:
            first = next(iter(self.cache))
            del self.cache[first]
        self.cache[key] = value
