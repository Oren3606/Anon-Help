#skeleton to be complete in future

class AnonHelpBaseException(Exception):
    def __init__(self, *args, **kwargs):
        super().__init__(*args)
        self.kwargs = kwargs

class _GeneralException(AnonHelpBaseException):
    pass

class GeneralLogicException(_GeneralException):
    pass

class _NotInitializedException(AnonHelpBaseException):
    pass

class ServerNotInitializedException(_NotInitializedException):
    def __init__(self, *args, **kwargs):
        super().__init__("Server is not initialized.")

class OperatorNotInitializedException(_NotInitializedException):
    def __init__(self, *args, **kwargs):
        super().__init__("Operator is not initialized.")

class _ConfigException(AnonHelpBaseException):
    pass

class ConfigFileNotFoundException(_ConfigException):
    pass

class ConfigKeyNotFoundException(_ConfigException):
    pass
