class FreqStack:

    def __init__(self):
        self.hm = {}
        self.groups = {}
        self.max_f = 0

    def push(self, val: int) -> None:
        self.hm[val] = self.hm.get(val, 0) + 1
        f = self.hm[val]
        if f not in self.groups:
            self.groups[f] = []
        
        self.groups[f].append(val)
        self.max_f = max(self.max_f, f)

    def pop(self) -> int:
        val = self.groups[self.max_f].pop()
        self.hm[val] -= 1

        if not self.groups[self.max_f]:
            self.max_f -= 1

        return val
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()