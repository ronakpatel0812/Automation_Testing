import json
import random
import string
import time
import pathlib
from typing import List, Dict, Any


_HERE = pathlib.Path(__file__).parent
_REGISTERED_USERS_FILE = _HERE / "registered_users.json"


def _random_name(prefix: str, length: int = 6) -> str:
    letters = string.ascii_lowercase
    return f"{prefix}{''.join(random.choice(letters) for _ in range(length)).capitalize()}"


def build_user_data() -> dict:
    """Build dynamic user data for registration and login."""
    timestamp = int(time.time())
    first_name = _random_name("Test")
    last_name = _random_name("User")
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=4))
    email = f"{first_name.lower()}.{last_name.lower()}.{timestamp}.{suffix}@example.com"

    return {
        "gender": "Male",
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "password": "Password123!",
        "confirm_password": "Password123!",
        "remember_me": False,
    }


def _load_registered_users() -> List[Dict[str, Any]]:
    """Load registered users from JSON file if present, otherwise return empty list."""
    if not _REGISTERED_USERS_FILE.exists():
        return []
    try:
        with _REGISTERED_USERS_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
    except Exception:
        return []
    return []


def save_registered_user(user: Dict[str, Any]) -> None:
    """Persist a registered user into the JSON registry and update in-memory list."""
    users = _load_registered_users()
    # store a sanitized shallow copy (avoid keeping references)
    users.append({k: v for k, v in user.items()})
    try:
        with _REGISTERED_USERS_FILE.open("w", encoding="utf-8") as f:
            json.dump(users, f, indent=2, ensure_ascii=False)
    except Exception:
        # best-effort: ignore file write failures but keep in-memory list updated
        pass


# module-level data
USER_DATA = build_user_data()
REGISTERED_USERS: List[Dict[str, Any]] = _load_registered_users()


def add_registered_user_to_memory(user: Dict[str, Any]) -> None:
    """Add user to in-memory registry and persist to disk."""
    REGISTERED_USERS.append({k: v for k, v in user.items()})
    save_registered_user(user)

REGISTERED_USERS = []
