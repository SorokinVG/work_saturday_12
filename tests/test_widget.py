import pytest

from src.widget import mask_account_card, get_date

# ============================================================
# mask_account_card
# ============================================================


def test_mask_account_card_visa():
    result = mask_account_card("Visa Platinum 7000792289606361")
    assert result == "Visa Platinum 7000 79** **** 6361"


def test_mask_account_card_maestro():
    result = mask_account_card("Maestro 7000792289606361")
    assert result == "Maestro 7000 79** **** 6361"


def test_mask_account_card_account_with_yo():
    result = mask_account_card("Счёт 72654108430136874305")
    assert result == "Счёт **4305"


def test_mask_account_card_account_without_yo():
    result = mask_account_card("Счет 73654108430135874305")
    assert result == "Счет **4305"


def test_mask_account_card_empty_raises():
    with pytest.raises(ValueError):
        mask_account_card("")


def test_mask_account_card_whitespace_raises():
    with pytest.raises(ValueError):
        mask_account_card("   ")


def test_mask_account_card_prefix_only_raises():
    with pytest.raises((ValueError, IndexError)):
        mask_account_card("Visa Platinum")


@pytest.mark.parametrize("bad", [None, 12345])
def test_mask_account_card_non_string_raises(bad):
    with pytest.raises((TypeError, AttributeError)):
        mask_account_card(bad)


# ============================================================
# get_date
# ============================================================


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("2024-03-11T02:26:18.671407", "11.03.2024"),
        ("2024-01-01T00:00:00", "01.01.2024"),
        ("2024-12-31T23:59:59", "31.12.2024"),
        ("2024-02-29T12:00:00", "29.02.2024"),
    ],
)
def test_get_date_valid(raw, expected):
    assert get_date(raw) == expected


@pytest.mark.parametrize("bad", ["", "not-a-date", "2024-13-45T99:99:99"])
def test_get_date_invalid_string_raises(bad):
    with pytest.raises(ValueError):
        get_date(bad)


@pytest.mark.parametrize("bad", [None, 12345])
def test_get_date_non_string_raises(bad):
    with pytest.raises((TypeError, AttributeError)):
        get_date(bad)
