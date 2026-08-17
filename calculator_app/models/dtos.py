from dataclasses import dataclass
from typing import Union

Number = Union[int, float]

@dataclass
class CalculationRequest:
    operand_a: Number
    operand_b: Number
    operation: str

@dataclass
class CalculationResult:
    result: Number
    operation_type: str
