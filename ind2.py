import re


def words_intersection(text1: str, text2: str):
    words1 = set(map(str.lower, re.findall(r"\w+", text1)))
    words2 = set(map(str.lower, re.findall(r"\w+", text2)))

    if len(words1) == 0 or len(words2) == 0:
        raise ValueError("Строки должны содержать хотя бы одно слово")

    return words1 & words2


def main():
    while True:
        text1 = input("Введите первое предложение: ").strip()
        text2 = input("Введите второе предложение: ").strip()
        try:
            inter = words_intersection(text1, text2)
        except ValueError:
            print("Одно из предложений не содержит слов")
            continue
        print("Слова, встречающиеся в обоих предложениях:")
        print(*inter, sep=", ", end=".\n")
        answer = input("Повторить? (д/н): ").strip().lower()
        while answer not in ("д", "н"):
            print("Пожалуйста, введите д или н")
            answer = input("Повторить? (д/н): ").strip().lower()
        if answer == "н":
            break


if __name__ == "__main__":
    main()
