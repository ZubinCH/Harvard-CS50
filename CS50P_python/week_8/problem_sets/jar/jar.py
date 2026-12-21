class Jar:
    def __init__(self, capacity=12, size=0):
        self.capacity = capacity
        self.size = size

    def __str__(self):
        return self.size * "🍪"

    def deposit(self, n: int):
        if n < 0 or not isinstance(n, int):
            raise ValueError
        self.size += n

    def withdraw(self, n: int):
        if n < 0 or not isinstance(n, int):
            raise ValueError
        self.size -= n


    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, capacity: int):
        if capacity < 0:
            raise ValueError
        self._capacity = capacity

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, size: int):
        if not 0 <= size <= self.capacity:
            raise ValueError
        self._size = size
        
