import pytest

from config import BASE_URL, TOKEN
from project_api import ProjectApi


@pytest.fixture
def project_api():
    if not TOKEN:
        pytest.fail("Не задана переменная YOUGILE_TOKEN")

    return ProjectApi(TOKEN, BASE_URL)
