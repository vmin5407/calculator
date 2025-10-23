class Math:
    def __init__(self, a=0.0, b=0.0):
        self.a = a
        self.b = b

    def addition(self):
        return f'Результат: {self.a + self.b}'

    def multiplication(self):
        return f'Результат: {self.a * self.b:.2f}'

    def division(self):
        return f'Результат: {self.a/self.b:.2f}'

    def subtraction(self):
        return f'Результат: {self.a - self.b}'


problem = Math(9.08, 5)
print(problem.subtraction())
print(problem.addition())
print(problem.multiplication())
print(problem.division())
