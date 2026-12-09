import os

BASE_URL = os.getenv(
    "YOUGILE_BASE_URL",
    "https://yougile.com/api-v2"
)

TOKEN = os.getenv("YOUGILE_TOKEN", "")

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}
