# Модуль documents.py
# Содержит учебную логику регистрации документов в системе "Делопроизводство"


class Document:
    """Класс служебного документа."""

    def __init__(self, number, title, author, executor):
        self.number = number
        self.title = title
        self.author = author
        self.executor = executor
        self.status = "Зарегистрирован"

    def change_status(self, new_status):
        """Изменяет статус документа."""
        allowed_statuses = [
            "Зарегистрирован",
            "На рассмотрении",
            "На исполнении",
            "Исполнен",
            "В архиве"
        ]

        if new_status not in allowed_statuses:
            raise ValueError("Недопустимый статус документа")

        self.status = new_status

    def get_info(self):
        """Возвращает сведения о документе."""
        return {
            "number": self.number,
            "title": self.title,
            "author": self.author,
            "executor": self.executor,
            "status": self.status
        }


def register_document(number, title, author, executor):
    """Регистрирует новый документ."""
    return Document(number, title, author, executor)


def archive_document(document):
    """Переводит документ в архив."""
    document.change_status("В архиве")
    return document