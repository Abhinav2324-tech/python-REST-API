"""
HTTP Client

UC1 - Handle HTTP requests using the requests library.
UC7 - Send JSON and authorization headers with every request.
UC8 - Handle transport and HTTP errors consistently.
"""

import requests

from api_client.config import BASE_URL, TIMEOUT, get_headers
from api_client.exceptions import (
    BadRequestError,
    NetworkError,
    RequestTimeoutError,
    ResourceNotFoundError,
    ResponseError,
    ServerError,
    UnauthorizedError,
    UnsupportedMethodError,
)


class APIClient:

    def __init__(self):
        self.base_url = BASE_URL
        self.timeout = TIMEOUT

        # UC7 - Configure headers once for the client
        self.headers = get_headers()

    # UC1 - Expose GET, POST, PUT and DELETE
    def get(self, endpoint):
        return self._request("GET", endpoint)

    def post(self, endpoint, data):
        return self._request("POST", endpoint, data)

    def put(self, endpoint, data):
        return self._request("PUT", endpoint, data)

    def delete(self, endpoint):
        return self._request("DELETE", endpoint)

    # UC8 - Validate methods and translate request failures
    def _request(self, method, endpoint, data=None):
        if method not in ("GET", "POST", "PUT", "DELETE"):
            raise UnsupportedMethodError("Unsupported HTTP method.")

        try:
            response = requests.request(
                method,
                self.base_url + endpoint,
                headers=self.headers,
                json=data,
                timeout=self.timeout,
                allow_redirects=False,
            )
        except requests.Timeout:
            raise RequestTimeoutError("The request timed out. Please try again.") from None
        except requests.RequestException:
            raise NetworkError("Could not complete the HTTP request. Check your connection.") from None

        self._check_status(response.status_code)
        return response

    # UC8 - Handle HTTP response codes
    @staticmethod
    def _check_status(status):
        if 200 <= status < 300:
            return
        if status == 400:
            raise BadRequestError("HTTP 400: The API rejected the request.")
        if status == 401:
            raise UnauthorizedError("HTTP 401: Check your API key.")
        if status == 404:
            raise ResourceNotFoundError("HTTP 404: The requested resource was not found.")
        if 500 <= status < 600:
            raise ServerError(f"HTTP {status}: The API encountered a server error.")
        raise ResponseError(f"HTTP {status}: Unexpected response from the API.")
