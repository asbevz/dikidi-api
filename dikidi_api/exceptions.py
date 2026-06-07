"""Кастомные исключения для Dikidi API."""


class DikidiError(Exception):
    """Базовое исключение библиотеки."""


class AuthError(DikidiError):
    """Ошибка авторизации."""


class ApiError(DikidiError):
    """Ошибка при выполнении запроса к API."""

    def __init__(self, message: str, status_code: int | None = None, response_body: str | None = None):
        self.status_code = status_code
        self.response_body = response_body
        super().__init__(message)
