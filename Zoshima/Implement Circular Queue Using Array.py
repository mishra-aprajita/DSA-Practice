class myQueue:

    def __init__(self, cap):
        self.capacity = cap
        self.arr = [0] * cap
        self.front = 0
        self.size = 0

    def enqueue(self, x):
        if self.size == self.capacity:
            return

        rear = (self.front + self.size) % self.capacity
        self.arr[rear] = x
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            return -1

        x = self.arr[self.front]
        self.front = (self.front + 1) % self.capacity
        self.size -= 1

        return x

    def getFront(self):
        if self.size == 0:
            return -1

        return self.arr[self.front]

    def getRear(self):
        if self.size == 0:
            return -1

        rear = (self.front + self.size - 1) % self.capacity
        return self.arr[rear]