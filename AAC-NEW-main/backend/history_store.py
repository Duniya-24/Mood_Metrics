import os, json
from threading import Lock

HISTORY_FILE = "user_emotion_history.json"
_history_lock = Lock()

def _read_all():
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except:
            return []

def _write_all(data):
    with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def save_emotion_record(record):
    with _history_lock:
        history = _read_all()
        history.append(record)
        _write_all(history)

def get_history():
    return _read_all()
