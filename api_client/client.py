"""
HTTP Client

UC1 - Handle HTTP requests using the requests library.
UC7 - Send JSON and authorization headers with every request.
"""

import requests

from api_client.config import BASE_URL, TIMEOUT, get_headers


class APIClient:

    def __init__(self):
        self.base_url = BASE_URL
        self.timeout = TIMEOUT

        # UC7 - Configure headers once for the client
        self.headers = get_headers()

    def get(self, endpoint):
        url = self.base_url + endpoint

        return requests.get(
            url,
            headers=self.headers,
            timeout=self.timeout
        )

    def post(self, endpoint, data):
        url = self.base_url + endpoint

        return requests.post(
            url,
            json=data,
            headers=self.headers,
            timeout=self.timeout
        )

    def put(self, endpoint, data):
        url = self.base_url + endpoint

        return requests.put(
            url,
            json=data,
            headers=self.headers,
            timeout=self.timeout
        )

    def delete(self, endpoint):
        url = self.base_url + endpoint

        return requests.delete(
            url,
            headers=self.headers,
            timeout=self.timeout
        )