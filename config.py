class Config:
    def __init__(self, defaults=None):
        # BUG: mutable default used without copying
        self.settings = defaults or {}

    def set(self, key, value):
        self.settings[key] = value

    def get(self, key, default=None):
        return self.settings.get(key, default)

DEFAULT_SETTINGS = {'theme': 'light', 'lang': 'en'}

def create_config():
    return Config(DEFAULT_SETTINGS)
