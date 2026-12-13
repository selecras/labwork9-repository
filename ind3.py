def batch_generator(iterable, size: int):
    if not isinstance(size, int) or size < 1:
        raise ValueError("size должен быть натуральным числом")

    temp = []
    for elem in iterable:
        temp.append(elem)
        if len(temp) == size:
            yield temp
            temp = []
    if temp:
        yield temp


if __name__ == "__main__":
    lst = [1, 2, 3, 1, 4, 5, 6, 7, 8, 9, 10]
    st = {11, 12, 13, 15, 16, 121, 144}
    string = "abcdefghijklmnop"

    print("Список:")
    for i in batch_generator(lst, 3):
        print(i)

    print("\nМножество:")
    for i in batch_generator(st, 2):
        print(i)

    print("\nСтрока:")
    for i in batch_generator(string, 5):
        print(i)
