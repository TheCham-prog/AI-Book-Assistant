class AIServiceError(Exception):

    def __init__(self, provider, message):

        self.provider = provider

        self.message = message

        super().__init__(message)