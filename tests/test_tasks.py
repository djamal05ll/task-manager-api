import pytest


@pytest.mark.asyncio
async def test_create_task(auth_client):
    response = await auth_client.post("/tasks/", json={
        "title": "Test Task",
        "description": "Test Description",
        "priority": "high"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["status"] == "new"
    assert data["priority"] == "high"


@pytest.mark.asyncio
async def test_get_tasks(auth_client):
    await auth_client.post("/tasks/", json={"title": "Task 1"})
    await auth_client.post("/tasks/", json={"title": "Task 2"})
    response = await auth_client.get("/tasks/")
    assert response.status_code == 200
    assert len(response.json()) == 2


@pytest.mark.asyncio
async def test_update_task(auth_client):
    create = await auth_client.post("/tasks/", json={"title": "Old Title"})
    task_id = create.json()["id"]
    response = await auth_client.patch(f"/tasks/{task_id}", json={
        "title": "New Title",
        "status": "in_progress"
    })
    assert response.status_code == 200
    assert response.json()["title"] == "New Title"
    assert response.json()["status"] == "in_progress"


@pytest.mark.asyncio
async def test_delete_task(auth_client):
    create = await auth_client.post("/tasks/", json={"title": "To Delete"})
    task_id = create.json()["id"]
    response = await auth_client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204
    get = await auth_client.get(f"/tasks/{task_id}")
    assert get.status_code == 404


@pytest.mark.asyncio
async def test_task_not_found(auth_client):
    response = await auth_client.get("/tasks/9999")
    assert response.status_code == 404