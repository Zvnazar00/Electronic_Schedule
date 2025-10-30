class BusinessException(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)


class EntityNotFoundError(BusinessException):
    def __init__(self, entity_name: str, entity_id: int):
        super().__init__(f"{entity_name} з ID {entity_id} не знайдено")


class InsufficientPermissionsError(BusinessException):
    def __init__(self, required_role: str):
        super().__init__(f"Недостатньо прав. Потрібна роль: {required_role}")


class ValidationError(BusinessException):
    def __init__(self, field: str, message: str):
        super().__init__(f"Помилка валідації поля '{field}': {message}")


class ConflictError(BusinessException):
    def __init__(self, message: str):
        super().__init__(f"Конфлікт: {message}")
