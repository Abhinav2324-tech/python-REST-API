"""
Post Service

UC2 - Fetch all posts
UC3 - Fetch post by ID
UC4 - Create post
UC5 - Update post
UC6 - Delete post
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

    # UC4 - Create post
    def create_post(self, title, body, user_id):

        data = self._build_payload(title, body, user_id)
        response = self.client.post("/posts", data)
        response.raise_for_status()

        return response.json()

    # UC5 - Update post
    def update_post(self, post_id, title, body, user_id):

        if type(post_id) is not int or post_id <= 0:
            raise ValueError("Post ID must be a positive integer")

        data = self._build_payload(title, body, user_id)
        response = self.client.put(f"/posts/{post_id}", data)
        response.raise_for_status()

        return response.json()

    # UC6 - Delete post
    def delete_post(self, post_id):

        if type(post_id) is not int or post_id <= 0:
            raise ValueError("Post ID must be a positive integer")

        response = self.client.delete(f"/posts/{post_id}")
        response.raise_for_status()

        if not response.content.strip():
            return {}

        return response.json()

    def _build_payload(self, title, body, user_id):

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title must not be empty")

        if not isinstance(body, str) or not body.strip():
            raise ValueError("Body must not be empty")

        if type(user_id) is not int or user_id <= 0:
            raise ValueError("User ID must be a positive integer")

        return {
            "title": title.strip(),
            "body": body.strip(),
            "userId": user_id
        }
