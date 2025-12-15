class AppConfig:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self, db_url: str, cache_enabled: bool):
        if self._initialized:
            return
        self.db_url = db_url
        self.cache_enabled = cache_enabled
        self._initialized = True


if __name__ == "__main__":
    c1 = AppConfig("postgres://localhost", True)
    c2 = AppConfig("mysql://prod", False)

    print(c1 is c2)
    print(c1.db_url, c1.cache_enabled)
    print(c2.db_url, c2.cache_enabled)

    