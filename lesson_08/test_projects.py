from uuid import uuid4

import pytest


@pytest.fixture
def created_project(project_api):
    title = f"Тестовый проект {uuid4().hex}"

    response = project_api.create_project(title)
    assert response.status_code == 201

    project_id = response.json()["id"]

    return project_id, title


def test_create_project_positive(project_api):
    title = f"Новый проект {uuid4().hex}"

    response = project_api.create_project(title)

    assert response.status_code == 201
    assert "id" in response.json()


def test_create_project_negative(project_api):
    response = project_api.session.post(
        f"{project_api.base_url}/projects",
        json={},
        timeout=30
    )

    assert response.status_code == 400


def test_get_project_positive(project_api, created_project):
    project_id, title = created_project

    response = project_api.get_project(project_id)

    assert response.status_code == 200
    assert response.json()["title"] == title


def test_get_project_negative(project_api):
    response = project_api.get_project(
        "00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404


def test_update_project_positive(project_api, created_project):
    project_id, _ = created_project
    new_title = f"Обновленный проект {uuid4().hex}"

    response = project_api.update_project(project_id, new_title)

    assert response.status_code == 200

    updated_project = project_api.get_project(project_id)

    assert updated_project.status_code == 200
    assert updated_project.json()["title"] == new_title


def test_update_project_negative(project_api):
    response = project_api.update_project(
        "00000000-0000-0000-0000-000000000000",
        "Несуществующий проект"
    )

    assert response.status_code == 404
