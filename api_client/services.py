"""
Post Service

UC2 - Fetch all posts
UC3 - Fetch post by ID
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

    # UC3 - Fetch post by ID
    def get_post_by_id(self, post_id):

        if type(post_id) is not int or post_id <= 0:
            raise ValueError("Post ID must be a positive integer")

        response = self.client.get(f"/posts/{post_id}")

        response.raise_for_status()

        return response.json()