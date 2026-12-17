"""
HTTP Client

UC1 - Handle HTTP requests using the requests library.
"""

import requests

from api_client.config import BASE_URL, TIMEOUT


class APIClient:

    def __init__(self):
        self.base_url = BASE_URL
        self.timeout = TIMEOUT

    def get(self, endpoint):
        url = self.base_url + endpoint

        return requests.get(
            url,
            timeout=self.timeout
        )

    def post(self, endpoint, data):
        url = self.base_url + endpoint

        return requests.post(
            url,
            json=data,
            timeout=self.timeout
        )

    def put(self, endpoint, data):
        url = self.base_url + endpoint

        return requests.put(
            url,
            json=data,
            timeout=self.timeout
        )

    def delete(self, endpoint):
        url = self.base_url + endpoint

        return requests.delete(
            url,
            timeout=self.timeout
        )