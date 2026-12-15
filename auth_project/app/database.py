from app.config import ADMIN_PASSWORD, ADMIN_USERNAME
from app.security import hash_password

fake_users_db: dict[str, dict] = {}


def seed_admin() -> None:
    fake_users_db[ADMIN_USERNAME] = {
        "username": ADMIN_USERNAME,
        "hashed_password": hash_password(ADMIN_PASSWORD),
        "role": "admin",
    }