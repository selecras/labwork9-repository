import json
import re


def validate_number(number: str) -> str | None:
    if not isinstance(number, str):
        return None

    cleaned = re.sub(r"[\s\-\(\)]", "", number)
    if bool(re.match(r"^(\+7|8)9\d{9}$", cleaned)):
        return cleaned
    return None


def get_phonebook(filename: str = "phonebook.json") -> dict:
    if not isinstance(filename, str):
        raise TypeError("Filename must be string type")

    with open(filename) as file:
        data = json.load(file)

    return data


def save_phonebook(phonebook: dict, filename: str = "phonebook.json") -> bool:
    if not isinstance(phonebook, dict) or not isinstance(filename, str):
        return False

    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(phonebook, file, indent=4, ensure_ascii=False)
        return True
    except Exception:
        return False


def add_contact(phonebook: dict, name: str, number: str) -> dict:
    if not isinstance(phonebook, dict):
        raise TypeError("Phonebook must be dictionary type")

    if not isinstance(name, str):
        raise TypeError("Name must be string type")

    number = validate_number(number)
    if number is None:
        raise ValueError("Phone number is not correct")

    phonebook[name] = number
    return phonebook


def delete_contact(phonebook: dict, name: str) -> dict:
    if not isinstance(phonebook, dict):
        raise TypeError("Phonebook must be dictionary type")

    if not isinstance(name, str):
        raise TypeError("Name must be string type")

    del phonebook[name]
    return phonebook


def find_contact(phonebook: dict, name: str) -> str | None:
    if not isinstance(phonebook, dict):
        raise TypeError("Phonebook must be dictionary type")

    if not isinstance(name, str):
        raise TypeError("Name must be string type")

    return phonebook.get(name)


def main() -> None:
    print("=== ТЕЛЕФОННАЯ КНИГА ===")
    print("0. Выход")
    print("1. Просмотреть существующие контакты")
    print("2. Добавить контакт")
    print("3. Удалить контакт")
    print("4. Найти контакт")

    try:
        phonebook = get_phonebook()
    except Exception:
        phonebook = {}

    while True:
        choice = input("Выбор действия: ")
        while choice not in ("1", "2", "3", "4", "0"):
            print("Некорректный выбор")
            choice = input("Выбор действия: ")

        match choice:
            case "1":
                if phonebook:
                    for name, phone in phonebook.items():
                        print(f"{name}: {phone}")
                else:
                    print("Телефонная книга пуста")

            case "2":
                name = input("Введите имя: ")
                while name in phonebook:
                    print("Контакт уже существует. Сначала удалите существующий")
                    name = input("Введите имя: ")
                number = input("Введите номер: ")
                while validate_number(number) is None:
                    print("Некорректный номер")
                    number = input("Введите номер: ")
                try:
                    phonebook = add_contact(phonebook, name, number)
                    print("Контакт успешно добавлен")
                except Exception:
                    print("Не удалось добавить контакт")

            case "3":
                name = input("Введите имя: ")
                if name not in phonebook:
                    print("Контакта не существует")
                    continue
                try:
                    phonebook = delete_contact(phonebook, name)
                except Exception:
                    print("Не удалось удалить контакт")

            case "4":
                name = input("Введите имя: ")
                number = find_contact(phonebook, name)
                if number is not None:
                    print(f"{name}: {number}")
                else:
                    print("Контакт не найден")

            case "0":
                break

        if save_phonebook(phonebook):
            print("Телефонная книга сохранена")
        else:
            print("Ошибка сохранения телефонной книги")
        print()


if __name__ == "__main__":
    main()
