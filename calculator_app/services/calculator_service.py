from calculator_app.dao.math_dao import MathDao
from calculator_app.config.app_config import AppConfig
from calculator_app.models.dtos import CalculationRequest, CalculationResult
from calculator_app.exceptions.math_exceptions import UnsupportedOperationException

class CalculatorService:
    def __init__(self, math_dao: MathDao, config: AppConfig):
        self.dao = math_dao
        self.config = config

    def execute_calculation(self, request: CalculationRequest) -> CalculationResult:
        result_value = None
        
        if request.operation == "add":
            result_value = self.dao.add(request.operand_a, request.operand_b)
        elif request.operation == "subtract":
            result_value = self.dao.subtract(request.operand_a, request.operand_b)
        elif request.operation == "multiply":
            result_value = self.dao.multiply(request.operand_a, request.operand_b)
        elif request.operation == "divide":
            result_value = self.dao.divide(request.operand_a, request.operand_b)
        elif request.operation == "power":
            result_value = self.dao.power(request.operand_a, request.operand_b)
        elif request.operation == "square_root":
            result_value = self.dao.square_root(request.operand_a)
        else:
            raise UnsupportedOperationException(f"Unsupported operation: {request.operation}")
            
        if not self.config.allow_negative_results and result_value < 0:
            result_value = 0
            
        if isinstance(result_value, float):
            result_value = round(result_value, self.config.max_precision)
            
        return CalculationResult(result=result_value, operation_type=request.operation)
