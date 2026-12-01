import re

def get_mask_card_number(card_number: str) -> str:
    """
    Функция, которая принимает на вход номер карты и возвращает его маску
    :param card_number: строка
    """
    clean_number = card_number.replace(" ", "")
    length = len(clean_number)
    result = ""
    char_count = 0  # Счетчик для добавления пробелов

    for i in range(length):
        # Проверяем, нужно ли скрыть символ
        if i < 6 or i >= length - 4:
            result += clean_number[i]
        else:
            result += "*"
        char_count += 1
        # Добавляем пробел после каждого 4-го элемента
        if char_count == 4 and i != length - 1:
            result += " "
            char_count = 0
    return result





def get_mask_account(account_number: str) -> str:
    """
    Принимает номер счёта и возвращает его маску в формате ``**XXXX``.

    Из входной строки удаляются все нецифровые символы (пробелы, дефисы и т.п.).
    Если после очистки остаётся меньше 4 цифр — возвращается пустая строка.

    :param account_number: номер счёта (строка, может содержать разделители)
    :return: маска вида ``**XXXX`` или ``""`` при недостатке цифр

    Примеры:
        >>> get_mask_account("12345678901234567890")
        '**7890'
        >>> get_mask_account("123")
        ''
        >>> get_mask_account("")
        ''
    """
    if not isinstance(account_number, str):
        return ""

    clean_number = re.sub(r"\D", "", account_number)

    if len(clean_number) < 4:
        return ""

    return f"**{clean_number[-4:]}"


print(get_mask_card_number("7000792289606361"))
print(get_mask_account("73654108430135874305"))
print(get_mask_account("123"))