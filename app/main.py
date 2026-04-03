import jwt
from fastapi import FastAPI, Request

app = FastAPI()

SECRET_KEY = "super-secret-key"
ALGORITHM = "HS256"


def get_current_user(token: str) -> dict:
    """Decode JWT token and return user info."""
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    return payload


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/users")
def list_users(request: Request):
    # BUG: This directly accesses the header and calls jwt.decode without
    # checking if the header exists first. When Authorization is missing,
    # header.split() raises AttributeError → 500 instead of 401.
    header = request.headers.get("Authorization")
    scheme, token = header.split(" ", 1)
    user = get_current_user(token)

    # Fake user list (only accessible to authenticated users)
    return {
        "authenticated_as": user.get("sub"),
        "users": [
            {"id": 1, "name": "Alice"},
            {"id": 2, "name": "Bob"},
            {"id": 3, "name": "Charlie"},
        ],
    }
