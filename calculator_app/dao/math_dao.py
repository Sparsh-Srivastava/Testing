from abc import ABC, abstractmethod
from typing import Union

Number = Union[int, float]

class MathDao(ABC):
    @abstractmethod
    def add(self, a: Number, b: Number) -> Number:
        pass

    @abstractmethod
    def subtract(self, a: Number, b: Number) -> Number:
        pass

    @abstractmethod
    def multiply(self, a: Number, b: Number) -> Number:
        pass

    @abstractmethod
    def divide(self, a: Number, b: Number) -> float:
        pass

    @abstractmethod
    def power(self, base: Number, exponent: Number) -> Number:
        pass

    @abstractmethod
    def square_root(self, value: Number) -> float:
        pass
