"""
Command-Line Interface

UC9 - Run the interactive menu and display results and errors.
"""

import json

from api_client.exceptions import APIClientError, ValidationError
from api_client.services import PostService


# UC9 - Display the application menu
def display_menu():
    print("""
=================================
         REST API CLIENT
=================================
1. Fetch All Posts
2. Fetch Post by ID
3. Create New Post
4. Update Post
5. Delete Post
6. Exit
""")


# UC9 - Read numeric inputs and let the service validate their range
def read_id(label):
    try:
        return int(input(f"{label}: "))
    except ValueError:
        raise ValidationError(f"{label} must be a positive integer.") from None


def read_post_fields():
    title = input("Title: ")
    body = input("Body: ")
    user_id = read_id("User ID")
    return title, body, user_id


def display_post(post):
    print(json.dumps(post, indent=2))


# UC9 - Dispatch menu options through the post service
def run_operation(choice, service):
    if choice == "1":
        posts = service.get_all_posts()
        for post in posts:
            display_post(post)
        print(f"Total posts: {len(posts)}")
    elif choice == "2":
        display_post(service.get_post_by_id(read_id("Post ID")))
    elif choice == "3":
        post = service.create_post(*read_post_fields())
        print("Post created successfully (simulated).")
        display_post(post)
    elif choice == "4":
        post_id = read_id("Post ID")
        post = service.update_post(post_id, *read_post_fields())
        print("Post updated successfully (simulated).")
        display_post(post)
    elif choice == "5":
        post_id = read_id("Post ID")
        service.delete_post(post_id)
        print(f"Post {post_id} deleted successfully (simulated).")


# UC9 - Keep the menu running after recoverable errors
def main():
    try:
        service = PostService()
        while True:
            display_menu()
            choice = input("Enter your choice: ").strip()
            if choice == "6":
                print("Goodbye!")
                return
            if choice not in ("1", "2", "3", "4", "5"):
                print("Invalid choice. Enter a number from 1 to 6.")
                continue
            try:
                run_operation(choice, service)
            except APIClientError as error:
                print(f"Error: {error}")
            except (EOFError, KeyboardInterrupt):
                raise
            except Exception:
                print("An unexpected error occurred while processing this option.")
    except APIClientError as error:
        print(f"Error: {error}")
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
    except Exception:
        print("An unexpected error prevented the application from running.")


if __name__ == "__main__":
    main()
