from pathlib import Path
from typing import Any, cast

import pytest


# ============================================================
# Фикстуры для get_mask_card_number
# ============================================================

@pytest.fixture(params=[
    ("7000792289606361",    "7000 79** **** 6361"),
    ("1234567812345678",    "1234 56** **** 5678"),
    ("7000 7922 8960 6361", "7000 79** **** 6361"),
])
def valid_card(request: pytest.FixtureRequest) -> tuple[str, str]:
    return cast(tuple[str, str], request.param)


@pytest.fixture(params=["", "   ", "123", "1234567890123456789"])
def card_edge_case(request: pytest.FixtureRequest) -> str:
    return cast(str, request.param)


@pytest.fixture(params=[None, 12345, 12.5, [], {}])
def card_non_string(request: pytest.FixtureRequest) -> Any:
    return request.param


# ============================================================
# Фикстуры для get_mask_account
# ============================================================

@pytest.fixture(params=[
    ("12345678901234567890", "**7890"),
    ("98765432109876543210", "**3210"),
    ("12345",                "**2345"),
    ("1234",                 "**1234"),
])
def valid_account(request: pytest.FixtureRequest) -> tuple[str, str]:
    return cast(tuple[str, str], request.param)


@pytest.fixture(params=["7365 4108 4301 3587 4305", "7365-4108-4301"])
def account_with_separators(request: pytest.FixtureRequest) -> str:
    return cast(str, request.param)


@pytest.fixture(params=["123", "12", "1", "", "   ", "---"])
def account_too_short(request: pytest.FixtureRequest) -> str:
    return cast(str, request.param)


@pytest.fixture(params=[None, 12345, 12.5, [], {}, object()])
def account_non_string(request: pytest.FixtureRequest) -> Any:
    return request.param


# ============================================================
# Фикстуры для mask_account_card
# ============================================================

@pytest.fixture(params=[
    ("Visa Platinum 7000792289606361", "Visa Platinum 7000 79** **** 6361"),
    ("Maestro 7000792289606361",       "Maestro 7000 79** **** 6361"),
    ("Счёт 73654108430135874305",      "Счёт **4305"),
    ("Счет 73654108430135874305",      "Счет **4305"),
])
def valid_account_card(request: pytest.FixtureRequest) -> tuple[str, str]:
    return cast(tuple[str, str], request.param)


@pytest.fixture(params=["", "   ", "Visa Platinum", None, 12345])
def bad_account_card(request: pytest.FixtureRequest) -> Any:
    return request.param


# ============================================================
# Фикстуры для get_date
# ============================================================

@pytest.fixture(params=[
    ("2024-03-11T02:26:18.671407", "11.03.2024"),
    ("2024-01-01T00:00:00",        "01.01.2024"),
    ("2024-12-31T23:59:59",        "31.12.2024"),
    ("2024-02-29T12:00:00",        "29.02.2024"),
])
def valid_date(request: pytest.FixtureRequest) -> tuple[str, str]:
    return cast(tuple[str, str], request.param)


@pytest.fixture(params=["", "not-a-date", "2024-13-45T99:99:99", None, 12345])
def bad_date(request: pytest.FixtureRequest) -> Any:
    return request.param


# ============================================================
# Фикстуры для name.py
# ============================================================

@pytest.fixture
def names_data_dir(tmp_path: Path) -> Path:
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "names.txt").write_text(
        "Иван 123\n"
        "Petr!\n"
        "Анна-Мария\n"
        "John Doe\n"
        "12345\n"
        "\n"
        "  Елена  \n",
        encoding="utf-8",
    )
    return tmp_path


@pytest.fixture
def empty_names_file(tmp_path: Path) -> Path:
    (tmp_path / "names.txt").write_text("", encoding="utf-8")
    return tmp_path


@pytest.fixture
def missing_file_path() -> str:
    return "does_not_exist.txt"


@pytest.fixture
def mixed_names() -> list[str]:
    return ["Иван", "John", "Анна", "Mary", "Пётр", "123", "", "Ёлка"]


@pytest.fixture
def russian_only() -> list[str]:
    return ["Иван", "Анна", "Пётр", "Ёлка"]


@pytest.fixture
def english_only() -> list[str]:
    return ["John", "Mary", "Alice", "Bob"]


@pytest.fixture
def unsorted_names() -> list[str]:
    return ["иван", "Анна", "пётр", "Борис"]


@pytest.fixture
def sorted_names_expected() -> list[str]:
    return ["Анна", "Борис", "иван", "пётр"]


# ============================================================
# Фикстуры для processing.py
# ============================================================

@pytest.fixture
def transactions_mixed() -> list[dict[str, Any]]:
    return [
        {"id": 1, "state": "EXECUTED", "date": "2024-03-11T02:26:18.671407"},
        {"id": 2, "state": "EXECUTED", "date": "2023-12-31T23:59:59.000000"},
        {"id": 3, "state": "CANCELED", "date": "2024-01-01T00:00:00.000000"},
        {"id": 4, "state": "PENDING",  "date": "2024-06-15T12:30:00.000000"},
        {"id": 5, "state": "EXECUTED", "date": "2024-01-01T00:00:00.000000"},
        {"id": 6, "state": "CANCELED", "date": "2025-02-28T10:00:00.000000"},
    ]


@pytest.fixture
def transactions_executed(transactions_mixed: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [t for t in transactions_mixed if t["state"] == "EXECUTED"]


@pytest.fixture
def transactions_canceled(transactions_mixed: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [t for t in transactions_mixed if t["state"] == "CANCELED"]


@pytest.fixture
def transactions_unsorted() -> list[dict[str, Any]]:
    return [
        {"id": 1, "state": "EXECUTED", "date": "2024-03-11T02:26:18.000000"},
        {"id": 2, "state": "EXECUTED", "date": "2022-01-01T00:00:00.000000"},
        {"id": 3, "state": "EXECUTED", "date": "2023-06-15T12:00:00.000000"},
    ]


@pytest.fixture
def transactions_same_date() -> list[dict[str, Any]]:
    return [
        {"id": 1, "state": "EXECUTED", "date": "2024-03-11T02:26:18.000000"},
        {"id": 2, "state": "EXECUTED", "date": "2024-03-11T02:26:18.000000"},
        {"id": 3, "state": "EXECUTED", "date": "2024-03-11T02:26:18.000000"},
    ]


@pytest.fixture
def transactions_missing_state() -> list[dict[str, Any]]:
    return [{"id": 1, "date": "2024-03-11T02:26:18.671407"}]


@pytest.fixture
def transactions_missing_date() -> list[dict[str, Any]]:
    return [{"id": 1, "state": "EXECUTED"}]


@pytest.fixture
def transactions_mixed_missing_fields() -> list[dict[str, Any]]:
    return [
        {"id": 1, "state": "EXECUTED", "date": "2024-03-11T02:26:18.000000"},
        {"id": 2},
        {"id": 3, "state": "EXECUTED"},
        {"id": 4, "date": "2022-01-01T00:00:00.000000"},
    ]


@pytest.fixture
def empty_transactions() -> list[dict[str, Any]]:
    return []