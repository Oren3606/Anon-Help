class AnonHelpBaseException(Exception):
    def __init__(self, *args, **kwargs):
        super().__init__(*args)
        self.kwargs = kwargs

class GeneralException(AnonHelpBaseException):
    pass

class GeneralLogicException(GeneralException):
    pass

class NotInitializedException(AnonHelpBaseException):
    pass
