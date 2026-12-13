from threading import Lock


class AppConfig:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return

        self.settings = {
            "app_name": "Python Ecommerce",
            "currency": "USD",
            "tax_percentage": 8.0,
            "debug": True,
        }

        self._initialized = True

    def get(self, key: str, default=None):
        return self.settings.get(key, default)

    def set(self, key: str, value):
        self.settings[key] = value

    def __repr__(self):
        return f"AppConfig({self.settings!r})"
