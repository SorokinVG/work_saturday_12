import pytest
# Функция импортируется из модуля masks
from masks import get_mask_card_number
from masks import get_mask_account

# 1. Тестирование правильности маскирования номера карты
@pytest.mark.parametrize("card_number, expected", [
    ("7000792289606361", "7000 79** **** 6361"), # Стандартный 16-значный номер
    ("1234567890123456", "1234 56** **** 3456"),
])
def test_get_mask_card_number_correct_masking(card_number, expected):
    assert get_mask_card_number(card_number) == expected

# 2. Проверка работы на различных входных форматах и граничных случаях
@pytest.mark.parametrize("card_number, expected", [
    ("1234567890123456789", "1234 56** **** ***6 789"), # Нестандартная длина (19 цифр)
    ("12345678901", "1234 56*8 901"),                 # Нестандартная длина (11 цифр)
    ("1234567890", "1234 5678 90"),                   # Очень короткий номер (граничный случай)
])
def test_get_mask_card_number_various_formats(card_number, expected):

    assert get_mask_card_number(card_number) == expected

# 3. Проверка обработки строк, где отсутствует номер карты
@pytest.mark.parametrize("empty_input", [
    "",          # Пустая строка
    "   ",       # Строка из пробелов

])
def test_get_mask_card_number_empty_or_invalid(empty_input):
    # Функция должна корректно обрабатывать такие случаи.
    # В зависимости от реализации, она может возвращать пустую строку,
    # или выбрасывать исключение (ValueError).
    # Пример, если она возвращает пустую строку:
    assert get_mask_card_number(empty_input) == ""
    # Или, если она выбрасывает ошибку:
    #with pytest.raises(ValueError):
     #   get_mask_card_number(empty_input)




# 1. Тестирование правильности маскирования
def test_get_mask_account_correct_masking():
    # Предполагаем, что функция берет последние 4 цифры и ставит перед ними **
    assert get_mask_account("12345678901234567890") == "**7890"

# 2. Проверка работы с различными форматами и длинами
@pytest.mark.parametrize("account_number, expected", [
        ("12345678901234567890", "**7890"),  # Стандартный 20-значный счет
        ("98765432109876543210", "**3210"),
        ("12345", "**2345"),  # Более короткий счет
    ])
def test_get_mask_account_various_formats(account_number, expected):
    assert get_mask_account(account_number) == expected

# 3. Проверка обработки счетов меньше ожидаемой длины
@pytest.mark.parametrize("short_account", [
    "123",  # Меньше 4 цифр
    "12",
    "1",
    ""  # Пустая строка
])
def test_get_mask_account_short_input(short_account):
    # В зависимости от логики вашей функции, она может возвращать
    # исходную строку, пустую строку или выбрасывать ValueError.
    # Пример, если она просто возвращает то, что есть, без звездочек:
    # assert get_mask_account(short_account) == short_account

    # Или если она должна возвращать пустую строку при недостатке данных:
    assert get_mask_account(short_account) == ""

    # Раскомментируйте, если ваша функция кидает ошибку:
    #with pytest.raises(ValueError):
        #get_mask_account(short_account)