import jwt
from fastapi import FastAPI, HTTPException, Request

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
    header = request.headers.get("Authorization")
    if not header or not header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Not authenticated")
    token = header.split(" ", 1)[1]
    try:
        user = get_current_user(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

    # Fake user list (only accessible to authenticated users)
    return {
        "authenticated_as": user.get("sub"),
        "users": [
            {"id": 1, "name": "Alice"},
            {"id": 2, "name": "Bob"},
            {"id": 3, "name": "Charlie"},
        ],
    }
