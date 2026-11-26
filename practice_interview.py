class Cache:
    def __init__(self, size):
        self.cache = {}
        self.size = size

    def get(self, key):
        try:
            if key in self.cache:
                return self.cache[key]
        except KeyError:
            return 'key not found'

    def put(self, key, value):
        if key in self.cache:
            self.cache.update(key) = value
        else:
            if len(self.cache) < self.size:
                self.cache[key] = value
            else:
                print('Capacity reached')

        