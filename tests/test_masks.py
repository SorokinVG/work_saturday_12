from typing import Any

from src.masks import get_mask_account, get_mask_card_number

# ============================================================
# get_mask_card_number
# ============================================================


def test_get_mask_card_number_valid(valid_card: tuple[str, str]) -> None:
    raw, expected = valid_card
    assert get_mask_card_number(raw) == expected


def test_get_mask_card_number_edge_case_does_not_crash(card_edge_case: str) -> None:
    """Граничные входы: функция должна вернуть строку, не упасть."""
    result = get_mask_card_number(card_edge_case)
    assert isinstance(result, str)


def test_get_mask_card_number_non_string_raises_or_returns_str(
    card_non_string: Any,
) -> None:
    """Не-строки: либо TypeError/AttributeError, либо пустая строка — фиксируем контракт."""
    try:
        result = get_mask_card_number(card_non_string)
        assert isinstance(result, str)
    except (TypeError, AttributeError):
        pass  # допустимый контракт


# ============================================================
# get_mask_account
# ============================================================


def test_get_mask_account_valid(valid_account: tuple[str, str]) -> None:
    raw, expected = valid_account
    assert get_mask_account(raw) == expected


def test_get_mask_account_with_separators(account_with_separators: str) -> None:
    result = get_mask_account(account_with_separators)
    assert result.startswith("**")
    assert len(result) == 6


def test_get_mask_account_too_short_returns_empty(account_too_short: str) -> None:
    assert get_mask_account(account_too_short) == ""


def test_get_mask_account_non_string_returns_empty(
    account_non_string: Any,
) -> None:
    assert get_mask_account(account_non_string) == ""