"""
Application Exceptions

UC8 - Report configuration, input, transport, and response errors.
"""


# UC8 - Base class for errors that the CLI can display
class APIClientError(Exception):
    pass


class ConfigurationError(APIClientError, ValueError):
    pass


class ValidationError(APIClientError, ValueError):
    pass


class UnsupportedMethodError(APIClientError):
    pass


class BadRequestError(APIClientError):
    pass


class UnauthorizedError(APIClientError):
    pass


class ResourceNotFoundError(APIClientError):
    pass


class ServerError(APIClientError):
    pass


class NetworkError(APIClientError):
    pass


class RequestTimeoutError(NetworkError):
    pass


class ResponseError(APIClientError):
    pass
