class MinStack:

    def __init__(self):
        self.buffer = []

    def push(self, val: int) -> None:
        if len(self.buffer) == 0:
            self.buffer.append((val,val))
        else:
            current_min = self.buffer[-1][1]
            if val < current_min:
                self.buffer.append((val,val))
            else:
                self.buffer.append((val,current_min))


    def pop(self) -> None:
        return self.buffer.pop()[0]

    def top(self) -> int:
        return self.buffer[-1][0]

    def getMin(self) -> int:
        return self.buffer[-1][1]
        
