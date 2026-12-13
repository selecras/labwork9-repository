import json


def validate_quantity(quantity: str | int) -> int | None:
    if type(quantity) not in (str, int):
        return None

    try:
        quantity = int(quantity)
    except ValueError:
        return None

    if quantity < 0:
        return None

    return quantity


def get_inventory(filename: str = "inventory.json") -> dict[str, int]:
    if not isinstance(filename, str):
        raise TypeError("Filename must be string type")

    with open(filename, encoding="utf-8") as file:
        data = json.load(file)

    return data


def save_inventory(inventory: dict[str, int], filename: str = "inventory.json") -> bool:
    if not isinstance(inventory, dict) or not isinstance(filename, str):
        return False

    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(inventory, file, indent=4, ensure_ascii=False)
        return True
    except Exception:
        return False


def add_product(inventory: dict[str, int], name: str, quantity: int) -> dict[str, int]:
    if not isinstance(inventory, dict):
        raise TypeError("Inventory must be dictionary type")

    if not isinstance(name, str):
        raise TypeError("Name must be string type")

    quantity = validate_quantity(quantity)
    if quantity is None:
        raise ValueError("Quantity is not correct")

    if name in inventory:
        raise ValueError("Product already exists")

    inventory[name] = quantity
    return inventory


def delete_product(inventory: dict[str, int], name: str) -> dict[str, int]:
    if not isinstance(inventory, dict):
        raise TypeError("Inventory must be dictionary type")

    if not isinstance(name, str):
        raise TypeError("Name must be string type")

    del inventory[name]
    return inventory


def find_product(inventory: dict[str, int], name: str) -> int | None:
    if not isinstance(inventory, dict):
        raise TypeError("Inventory must be dictionary type")

    if not isinstance(name, str):
        raise TypeError("Name must be string type")

    return inventory.get(name)


def update_quantity(
    inventory: dict[str, int], name: str, quantity: int
) -> dict[str, int]:
    if not isinstance(inventory, dict):
        raise TypeError("Inventory must be dictionary type")

    if not isinstance(name, str):
        raise TypeError("Name must be string type")

    if name not in inventory:
        raise KeyError("Product not found")

    quantity = validate_quantity(quantity)
    if quantity is None:
        raise ValueError("Quantity is not correct")

    inventory[name] = quantity
    return inventory


def main() -> None:
    print("=== ИНВЕНТАРЬ ===")
    print("0. Выход")
    print("1. Просмотреть существующие товары")
    print("2. Добавить товар")
    print("3. Удалить товар")
    print("4. Найти товар")
    print("5. Обновить количество товара")

    try:
        inventory = get_inventory()
    except Exception:
        inventory = {}

    while True:
        choice = input("Выбор действия: ")

        while choice not in ("0", "1", "2", "3", "4", "5"):
            print("Некорректный выбор")
            choice = input("Выбор действия: ")

        match choice:
            case "1":
                if inventory:
                    for name, quantity in inventory.items():
                        print(f"{name}: {quantity} шт.")
                else:
                    print("Инвентарь пуст")

            case "2":
                name = input("Введите название товара: ")

                while name in inventory:
                    print("Товар уже существует")
                    name = input("Введите название товара: ")

                quantity = validate_quantity(input("Введите количество: "))

                while quantity is None:
                    print("Некорректное количество")
                    quantity = validate_quantity(input("Введите количество: "))

                try:
                    inventory = add_product(inventory, name, quantity)
                    print("Товар успешно добавлен")
                except Exception:
                    print("Не удалось добавить товар")
                    continue

            case "3":
                name = input("Введите название товара: ")

                if name not in inventory:
                    print("Товар не существует")
                    continue

                try:
                    inventory = delete_product(inventory, name)
                    print("Товар успешно удалён")
                except Exception:
                    print("Не удалось удалить товар")
                    continue

            case "4":
                name = input("Введите название товара: ")
                quantity = find_product(inventory, name)

                if quantity is not None:
                    print(f"{name}: {quantity} шт.")
                else:
                    print("Товар не найден")

            case "5":
                name = input("Введите название товара: ")

                if name not in inventory:
                    print("Товар не существует")
                    continue

                quantity = validate_quantity(input("Введите новое количество: "))

                while quantity is None:
                    print("Некорректное количество")
                    quantity = validate_quantity(input("Введите новое количество: "))

                try:
                    inventory = update_quantity(inventory, name, quantity)
                    print("Количество успешно обновлено")
                except Exception:
                    print("Не удалось обновить количество")
                    continue

            case "0":
                break

        if choice in ("2", "3", "5"):
            if save_inventory(inventory):
                print("Инвентарь сохранён")
            else:
                print("Ошибка сохранения инвентаря")

        print()


if __name__ == "__main__":
    main()
