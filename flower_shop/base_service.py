# base_service.py
# Базовый сервисный класс

class BaseService:
    def __init__(self, db):
        self.db = db  # общее поле, поднятое в базовый класс

    def get_database(self):
        """Возвращает ссылку на базу данных."""
        return self.db
