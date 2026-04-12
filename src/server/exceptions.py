from common.exceptions import NotInitializedException

class ServerNotInitializedException(NotInitializedException):
    def __init__(self, *args, **kwargs):
        super().__init__("Server is not initialized.")
