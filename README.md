# Python REST API Client

A command-line Python application that communicates with the
JSONPlaceholder REST API using the requests library.

The application demonstrates HTTP requests, CRUD operations,
JSON handling, headers, API key handling and exception handling.

## Objectives and tools

Use Python to send JSON requests, interpret HTTP responses, validate input,
and recover from common errors in an interactive menu. The project uses
`requests`, `python-dotenv`, a virtual environment, Git and GitHub,
and a Postman collection with a dedicated environment.

## Project structure

```text
python-REST-API/
├── api_client/
│   ├── __init__.py
│   ├── config.py
│   ├── client.py
│   ├── services.py
│   ├── exceptions.py
│   └── main.py
├── postman/
│   ├── JSONPlaceholder.postman_environment.json
│   └── REST_API_Client.postman_collection.json
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

The local `.env` and virtual environment are ignored by Git.

## Setup and run

Run these commands in Git Bash from the repository root:

```bash
python -m venv venv
source venv/Scripts/activate
python -m pip install -r requirements.txt
```

If you already have a virtual environment, start with the activation command.
Create a local `.env` only when it is missing:

```bash
if [ ! -f .env ]; then
  cp .env.example .env
fi
```

Set `API_KEY=demo_api_key` in `.env`, or set a demo `API_KEY` in your
shell. A shell variable takes precedence over the value in `.env`.
JSONPlaceholder accepts a simulated bearer key. Use a demo value for this API.

```bash
python -m api_client.main
```

Choose options 1–5 to fetch, create, update, or delete posts. Choose 6 to exit.

## Endpoints and observed results

Base URL is `https://jsonplaceholder.typicode.com`.

| Menu | Method and path | Expected | Python and Postman observed |
| --- | --- | --- | --- |
| 1. Fetch all posts | `GET /posts` | 200 | 200 and an array of 100 posts |
| 2. Fetch one post | `GET /posts/1` | 200 | 200 and the post with ID 1 |
| 3. Create a post | `POST /posts` | 201 | 201 and the submitted fields with ID 101 |
| 4. Update a post | `PUT /posts/1` | 200 | 200 and the updated fields with ID 1 |
| 5. Delete a post | `DELETE /posts/1` | 200 | 200 and an empty JSON object |

Replace `1` with the desired positive post ID for single-post requests.
POST and PUT accept `title`, `body`, and `userId`. JSONPlaceholder
simulates writes. Subsequent GET requests return the original dataset.

## Use cases

| UC | Functionality | Implementation |
| --- | --- | --- |
| UC1 | HTTP client | `APIClient` wraps `requests` and applies a timeout. |
| UC2 | Fetch all posts | `PostService.get_all_posts()` reads the list of posts. |
| UC3 | Fetch post by ID | `get_post_by_id()` validates the ID and reads one post. |
| UC4 | Create post | `create_post()` validates and sends a JSON payload. |
| UC5 | Update post | `update_post()` validates the ID and sends a replacement JSON payload. |
| UC6 | Delete post | `delete_post()` returns an empty result for a successful empty response. |
| UC7 | Headers and API key | `config.py` loads the demo key and sets JSON and bearer headers. |
| UC8 | Response and error handling | The client and service raise errors defined in `exceptions.py`. |
| UC9 | Menu-driven CLI | `main.py` routes menu choices to the service and displays results and errors. |
| UC10 | Postman testing | The collection verifies five endpoints using the project environment. |

The CLI calls `PostService` for validation, endpoint selection, and JSON
parsing. `PostService` calls `APIClient` for transport and HTTP status handling.
`config.py` supplies the base URL, timeout, and headers.
`exceptions.py` gives the CLI a common way to handle failures.

### HTTP status and error handling

| Status | CLI behavior |
| --- | --- |
| 200 | Displays the result or confirms deletion. |
| 201 | Confirms creation and displays the returned post. |
| 400 | Reports that the API rejected the request. |
| 401 | Prompts the user to check the API key. |
| 404 | Reports that the resource could not be found. |
| 500–599 | Reports an API server error. |

Other unexpected HTTP statuses, invalid JSON, connection failures, and
timeouts produce readable messages. The menu continues after recoverable
errors. Simulated tests covered HTTP 400, 401, 404, 429, 500, and 503,
transport failures, both timeout types, invalid JSON, empty DELETE replies,
invalid methods, missing configuration, and invalid input. A live request
for a missing post also confirmed HTTP 404.

## Run the Postman collection

1. Select **Import** and import both files from `postman/`.
2. Select **Python REST API Client - JSONPlaceholder** in the environment
   picker. It supplies `baseUrl` and a demo `apiKey`.
3. Open **Python REST API Client** under Collections. Select **Run**,
   then **Start run** with all five requests enabled.
4. Open the run results to inspect methods, resolved URLs, request headers,
   POST and PUT payloads, status codes, and JSON assertions.

You can also run the collection with Newman:

```bash
npx newman run postman/REST_API_Client.postman_collection.json \
  -e postman/JSONPlaceholder.postman_environment.json
```

On December 17, 2026, Postman Desktop and Newman each passed 22 of 22
assertions across all five live requests. The Newman run was also compared
directly with the Python client. HTTP status and complete parsed JSON matched
for every request, as summarized in the endpoint table.
