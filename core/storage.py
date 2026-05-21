import json
import os
from kivy.utils import platform

DATA_FILE = "connektor_data.json"

DEFAULT_DATA = {
    "active_profile": 0,
    "auto_login": False,
    "auto_login_confirmed": False,
    "accent_theme": "cyan",
    "profiles": [
        {"name": "Profile 1", "username": "082bel013", "password": ""},
        {"name": "Profile 2", "username": "", "password": ""},
        {"name": "Profile 3", "username": "", "password": ""},
    ]
}

def _get_data_path():
    if platform == 'android':
        from android.storage import app_storage_path
        return os.path.join(app_storage_path(), DATA_FILE)
    return DATA_FILE

def load_data():
    path = _get_data_path()
    if os.path.exists(path):
        try:
            with open(path, 'r') as f:
                return json.load(f)
        except:
            return DEFAULT_DATA.copy()
    return DEFAULT_DATA.copy()

def save_data(data):
    path = _get_data_path()
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)
