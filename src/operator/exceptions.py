from common.exceptions import NotInitializedException

class OperatorNotInitializedException(NotInitializedException):
    def __init__(self, *args, **kwargs):
        super().__init__("Operator is not initialized.")
