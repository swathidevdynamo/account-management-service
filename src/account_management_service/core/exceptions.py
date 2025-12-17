class DomainError(Exception):
    def __init__(self, message: str, code: str):
        self.code = code
        super().__init__(message)
        