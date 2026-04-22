
class ValidationError(Exception):
    """Raised when user input validation fails."""
    def _init_(self, message: str):
        super()._init_(message)


class OrderExecutionError(Exception):
    """Raised when order placement fails."""
    def _init_(self, message: str):
        super()._init_(message)