import requests


class ProjectApi:

    def __init__(self, token, base_url="https://yougile.com/api-v2"):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        })

    def create_project(self, title, idempotency_key=None):
        data = {"title": title}

        if idempotency_key:
            data["idempotencyKey"] = idempotency_key

        return self.session.post(
            f"{self.base_url}/projects",
            json=data,
            timeout=30
        )

    def get_project(self, project_id):
        return self.session.get(
            f"{self.base_url}/projects/{project_id}",
            timeout=30
        )

    def update_project(self, project_id, title):
        return self.session.put(
            f"{self.base_url}/projects/{project_id}",
            json={"title": title},
            timeout=30
        )
