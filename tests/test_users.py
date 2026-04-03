import jwt
import pytest
from httpx import ASGITransport, AsyncClient

from app.main import ALGORITHM, SECRET_KEY, app


@pytest.fixture
def valid_token():
    return jwt.encode({"sub": "alice"}, SECRET_KEY, algorithm=ALGORITHM)


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        resp = await client.get("/health")
    assert resp.status_code == 200


@pytest.mark.asyncio
async def test_users_without_auth_should_return_401():
    """This test exposes the bug: expect 401 but the app returns 500."""
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        resp = await client.get("/users")
    assert resp.status_code == 401, f"Expected 401 but got {resp.status_code}"


@pytest.mark.asyncio
async def test_users_with_valid_token(valid_token):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        resp = await client.get("/users", headers={"Authorization": f"Bearer {valid_token}"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["authenticated_as"] == "alice"
    assert len(data["users"]) == 3


@pytest.mark.asyncio
async def test_users_with_invalid_token():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        resp = await client.get("/users", headers={"Authorization": "Bearer bad-token"})
    assert resp.status_code == 401
