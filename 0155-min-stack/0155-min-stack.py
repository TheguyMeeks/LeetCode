class MinStack:
    currMin = math.inf

    def __init__(self):
        self.st = []
        self.minimum = []

    def push(self, value: int) -> None:
        if not self.st:
            self.minimum.append(value)
            self.st.append(value)
            self.currMin = self.minimum[-1]
            return

        if value < self.minimum[-1]:
            self.minimum.append(value)
            self.st.append(value)
        else: 
            self.minimum.append(self.minimum[-1])
            self.st.append(value)

    def pop(self):
        popped = self.st.pop()
        self.minimum.pop()
        return popped

    def top(self) -> int:
        return self.st[-1]

    def getMin(self) -> int:
        return self.minimum[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()