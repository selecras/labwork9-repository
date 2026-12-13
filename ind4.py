def dict_inversion(dictionary: dict) -> dict:
    return {
        value: [key for key in dictionary if dictionary[key] == value]
        for value in set(dictionary.values())
    }


if __name__ == "__main__":
    dictionary = {1: 2, 2: 1, 3: 4, 5: 1, 6: 7}

    print(dict_inversion(dictionary))
