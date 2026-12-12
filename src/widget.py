from datetime import datetime

from src.masks import get_mask_account, get_mask_card_number


def mask_account_card(data_string: str) -> str:
    """
    Принимает строку с типом и номером карты или счёта.
    Возвращает строку с замаскированным номером.
    """
    parts = data_string.split()
    if len(parts) < 2:
        raise ValueError(f"Ожидается '<тип> <номер>', получено: {data_string!r}")

    number = parts[-1]
    prefix = " ".join(parts[:-1])

    if not number.isdigit():
        raise ValueError(f"Номер должен состоять только из цифр: {number!r}")

    if "Счёт" in prefix or "Счет" in prefix:
        masked_number = get_mask_account(number)
    else:
        masked_number = get_mask_card_number(number)

    return f"{prefix} {masked_number}"


def get_date(date_string: str) -> str:
    """
    Принимает строку с датой в формате '2024-03-11T02:26:18.671407'
    и возвращает строку в формате 'ДД.ММ.ГГГГ' ('11.03.2024').
    """
    dt = datetime.fromisoformat(date_string)
    return dt.strftime("%d.%m.%Y")


if __name__ == "__main__":
    print(mask_account_card("Visa Platinum 7000792289606361"))
    print(mask_account_card("Maestro 7000792289606361"))
    print(mask_account_card("Счёт 72654108430136874305"))
    print(get_date("2024-03-11T02:26:18.671407"))
