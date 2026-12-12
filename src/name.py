import os
import re


def extract_names(filename: str, base_dir: str | None = None) -> list[str]:
    """
    Читает файл построчно, очищает строки от цифр и пунктуации
    (заменяет их на пробел), убирает пустые строки.

    :param filename: имя файла (например, "names.txt")
    :param base_dir: директория, где лежит файл. По умолчанию — папка data/
                     рядом с текущим модулем. Можно передать tmp-папку в тестах.
    :return: список очищенных непустых строк; [] если файл не найден
    """
    if base_dir is None:
        base_dir = os.path.join(os.path.dirname(__file__), "data")

    filepath = os.path.join(base_dir, filename)

    names_list: list[str] = []
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            for line in file:
                cleaned_line = re.sub(r"[\d\W_]+", " ", line).strip()
                if cleaned_line:
                    names_list.append(cleaned_line)
    except FileNotFoundError:
        print(f"Файл '{filepath}' не найден")
        return []

    return names_list


def separate_names(names_list: list[str]) -> tuple[list[str], list[str]]:
    """Разделяет список на русские и английские имена."""
    russian_names: list[str] = []
    english_names: list[str] = []
    for name in names_list:
        if re.search(r"[А-Яа-яЁё]", name):
            russian_names.append(name)
        elif re.search(r"[A-Za-z]", name):
            english_names.append(name)
    return russian_names, english_names


def save_sorted_to_file(
    names: list[str],
    filename: str,
    base_dir: str | None = None,
) -> list[str]:
    """
    Сортирует имена без учёта регистра и сохраняет их в файл (по одному на строку).

    :param names: список имён
    :param filename: имя файла (например, "russian_names.txt")
    :param base_dir: директория, где создать data/ и файл. По умолчанию — рядом
                     с текущим модулем. В тестах передаём tmp_path.
    :return: отсортированный список
    """
    if base_dir is None:
        base_dir = os.path.dirname(__file__)

    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)  # ← фикс: создаём data/ всегда

    sorted_names = sorted(names, key=str.lower)
    filepath = os.path.join(data_dir, filename)

    with open(filepath, "w", encoding="utf-8") as file:
        for name in sorted_names:
            file.write(f"{name}\n")

    print(f"Файл сохранён: {filepath}")
    return sorted_names


if __name__ == "__main__":
    source_file = "names.txt"

    all_names = extract_names(source_file)
    ru_names, en_names = separate_names(all_names)

    save_sorted_to_file(ru_names, "russian_names.txt")
    save_sorted_to_file(en_names, "english_names.txt")
