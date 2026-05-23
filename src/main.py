# Главный файл учебного прототипа информационной системы "Делопроизводство"

from documents import register_document
from users import get_permissions
from routes import show_route


def main():
    document = register_document(
        number="Д-001/2026",
        title="Служебная записка о согласовании договора",
        author="Сотрудник канцелярии",
        executor="Исполнитель отдела закупок"
    )

    print("Информационная система 'Делопроизводство'")
    print("Зарегистрирован документ:")
    print(document.get_info())

    document.change_status("На исполнении")
    print("После изменения статуса:")
    print(document.get_info())

    print("Маршрут движения документа:")
    for step in show_route():
        print("-", step)

    print("Права роли 'Руководитель':")
    for permission in get_permissions("Руководитель"):
        print("-", permission)


if __name__ == "__main__":
    main()