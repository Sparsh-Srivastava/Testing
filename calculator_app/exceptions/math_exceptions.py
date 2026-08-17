class CalculatorBaseException(Exception):
    pass

class DivisionByZeroException(CalculatorBaseException):
    pass

class NegativeSquareRootException(CalculatorBaseException):
    pass

class UnsupportedOperationException(CalculatorBaseException):
    pass
