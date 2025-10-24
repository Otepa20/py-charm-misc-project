class CCalculator:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def Sum(self):
        return self.x + self.y

    def Multiple(self):
        return self.x * self.y


MyCalc = CCalculator(2, 3)

print(MyCalc.Sum())
print(MyCalc.Multiple())

