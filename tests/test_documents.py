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


def test_change_status():
    document = register_document(
        number="Д-003/2026",
        title="Письмо о согласовании",
        author="Канцелярия",
        executor="Исполнитель"
    )
    document.change_status("На исполнении")
    assert document.status == "На исполнении"

if __name__ == "__main__":
    test_register_document()
    print("Тест регистрации документа успешно выполнен")