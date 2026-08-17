from calculator_app.config.app_config import AppConfig
from calculator_app.dao_impl.math_dao_impl import MathDaoImpl
from calculator_app.services.calculator_service import CalculatorService
from calculator_app.models.dtos import CalculationRequest

def main():
    config = AppConfig()
    dao = MathDaoImpl()
    service = CalculatorService(dao, config)
    
    request = CalculationRequest(operand_a=10, operand_b=5, operation="add")
    result = service.execute_calculation(request)
    print(f"Result of {request.operation}: {result.result}")
    
    request_div = CalculationRequest(operand_a=10, operand_b=3, operation="divide")
    result_div = service.execute_calculation(request_div)
    print(f"Result of {request_div.operation}: {result_div.result}")

if __name__ == "__main__":
    main()
