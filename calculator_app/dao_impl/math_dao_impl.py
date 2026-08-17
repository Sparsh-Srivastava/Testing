from calculator_app.dao.math_dao import MathDao, Number
from calculator_app.exceptions.math_exceptions import DivisionByZeroException, NegativeSquareRootException

class MathDaoImpl(MathDao):
    def add(self, a: Number, b: Number) -> Number:
        return a + b

    def subtract(self, a: Number, b: Number) -> Number:
        return a - b

    def multiply(self, a: Number, b: Number) -> Number:
        return a * b

    def divide(self, a: Number, b: Number) -> float:
        if b == 0:
            raise DivisionByZeroException("Division by zero")
        return a / b

    def power(self, base: Number, exponent: Number) -> Number:
        return base ** exponent

    def square_root(self, value: Number) -> float:
        if value < 0:
            raise NegativeSquareRootException("Square root of a negative number")
        return value ** 0.5
