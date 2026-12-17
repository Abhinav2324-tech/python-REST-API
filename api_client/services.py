"""
Post Service

UC2 - Fetch all posts
UC3 - Fetch post by ID
UC4 - Create post
UC5 - Update post
UC6 - Delete post
UC8 - Report invalid input and unexpected JSON.
"""

from api_client.client import APIClient
from api_client.exceptions import ResponseError, ValidationError


class PostService:

    def __init__(self):
        self.client = APIClient()

    # UC2 - Fetch all posts
    def get_all_posts(self):

        response = self.client.get("/posts")


        return self._parse_json(response, list)

    # UC3 - Fetch post by ID
    def get_post_by_id(self, post_id):

        if type(post_id) is not int or post_id <= 0:
            raise ValidationError("Post ID must be a positive integer")

        response = self.client.get(f"/posts/{post_id}")


        return self._parse_json(response, dict)

    # UC4 - Create post
    def create_post(self, title, body, user_id):

        data = self._build_payload(title, body, user_id)
        response = self.client.post("/posts", data)

        return self._parse_json(response, dict)

    # UC5 - Update post
    def update_post(self, post_id, title, body, user_id):

        if type(post_id) is not int or post_id <= 0:
            raise ValidationError("Post ID must be a positive integer")

        data = self._build_payload(title, body, user_id)
        response = self.client.put(f"/posts/{post_id}", data)

        return self._parse_json(response, dict)

    # UC6 - Delete post
    def delete_post(self, post_id):

        if type(post_id) is not int or post_id <= 0:
            raise ValidationError("Post ID must be a positive integer")

        response = self.client.delete(f"/posts/{post_id}")

        if not response.content.strip():
            return {}

        return self._parse_json(response, dict)

    def _build_payload(self, title, body, user_id):

        if not isinstance(title, str) or not title.strip():
            raise ValidationError("Title must not be empty")

        if not isinstance(body, str) or not body.strip():
            raise ValidationError("Body must not be empty")

        if type(user_id) is not int or user_id <= 0:
            raise ValidationError("User ID must be a positive integer")

        return {
            "title": title.strip(),
            "body": body.strip(),
            "userId": user_id
        }

    # UC8 - Parse JSON and check the expected top-level shape
    @staticmethod
    def _parse_json(response, expected_type):
        try:
            result = response.json()
        except ValueError:
            raise ResponseError("The API returned invalid JSON.") from None

        if not isinstance(result, expected_type):
            raise ResponseError("The API returned an unexpected JSON structure.")

        return result
