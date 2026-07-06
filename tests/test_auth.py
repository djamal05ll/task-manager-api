import pytest


@pytest.mark.asyncio
async def test_register(client):
    response = await client.post("/auth/register", json={
        "email": "new@test.com",
        "username": "newuser",
        "password": "password123"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "new@test.com"
    assert data["username"] == "newuser"
    assert "id" in data


@pytest.mark.asyncio
async def test_register_duplicate_email(client):
    await client.post("/auth/register", json={
        "email": "dup@test.com",
        "username": "user1",
        "password": "password123"
    })
    response = await client.post("/auth/register", json={
        "email": "dup@test.com",
        "username": "user2",
        "password": "password123"
    })
    assert response.status_code == 400


@pytest.mark.asyncio
async def test_login(client):
    await client.post("/auth/register", json={
        "email": "login@test.com",
        "username": "loginuser",
        "password": "password123"
    })
    response = await client.post("/auth/login", data={
        "username": "loginuser",
        "password": "password123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()


@pytest.mark.asyncio
async def test_login_wrong_password(client):
    await client.post("/auth/register", json={
        "email": "wrong@test.com",
        "username": "wronguser",
        "password": "password123"
    })
    response = await client.post("/auth/login", data={
        "username": "wronguser",
        "password": "wrongpassword"
    })
    assert response.status_code == 401