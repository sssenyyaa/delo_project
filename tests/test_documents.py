# Тестовый файл для проверки регистрации документа

import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from documents import register_document


def test_register_document():
    document = register_document(
        number="Д-002/2026",
        title="Приказ о назначении ответственного исполнителя",
        author="Руководитель",
        executor="Исполнитель"
    )

    assert document.number == "Д-002/2026"
    assert document.status == "Зарегистрирован"

    document.change_status("Исполнен")
    assert document.status == "Исполнен"


if __name__ == "__main__":
    test_register_document()
    print("Тест регистрации документа успешно выполнен")