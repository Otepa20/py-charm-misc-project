# Версия 0.0.1 от 24.12.2025


class CCalculator:
    def __init__(self, x, y):
        self.x = 2
        self.y = 3

    def Sum(self):
        return self.x + self.y

    def Multiple(self):
        return self.x * self.y

    def Dec(self, a, b):
        return a - b

MyCalc = CCalculator(2, 3)

print(MyCalc.Sum())
print(MyCalc.Multiple())

