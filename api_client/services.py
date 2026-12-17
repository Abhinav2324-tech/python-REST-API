"""
Post Service

UC2 - Fetch all posts from the REST API.
"""

from api_client.client import APIClient


class PostService:

    def __init__(self):
        self.client = APIClient()

    # UC2 - Fetch all posts
    def get_all_posts(self):

        response = self.client.get("/posts")

        response.raise_for_status()

        return response.json()