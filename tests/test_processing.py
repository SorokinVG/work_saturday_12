import pytest

from src.processing import filter_by_state, sort_by_date

# ============================================================
# filter_by_state
# ============================================================


def test_filter_by_state_default_executed(transactions_mixed, transactions_executed):
    """Без второго аргумента фильтрует по 'EXECUTED' (дефолт)."""
    result = filter_by_state(transactions_mixed)
    assert result == transactions_executed


def test_filter_by_state_explicit_canceled(transactions_mixed, transactions_canceled):
    result = filter_by_state(transactions_mixed, state="CANCELED")
    assert result == transactions_canceled


def test_filter_by_state_unknown_state_returns_empty(transactions_mixed):
    assert filter_by_state(transactions_mixed, state="UNKNOWN") == []


def test_filter_by_state_empty_list(empty_transactions):
    assert filter_by_state(empty_transactions, state="EXECUTED") == []


def test_filter_by_state_missing_key_skipped(transactions_missing_state):
    """Операция без 'state' не попадает ни в какой фильтр."""
    assert filter_by_state(transactions_missing_state, state="EXECUTED") == []
    assert filter_by_state(transactions_missing_state, state="") == []  # None != ""


def test_filter_by_state_preserves_order(transactions_mixed):
    """Порядок элементов в результате — как во входном списке."""
    result = filter_by_state(transactions_mixed, state="EXECUTED")
    ids = [t["id"] for t in result]
    assert ids == sorted(ids)  # в фикстуре EXECUTED идут по возрастанию id


def test_filter_by_state_does_not_mutate_input(transactions_mixed):
    """Функция возвращает новый список, вход не меняется."""
    snapshot = [t.copy() for t in transactions_mixed]
    filter_by_state(transactions_mixed, state="EXECUTED")
    assert transactions_mixed == snapshot


# ============================================================
# sort_by_date
# ============================================================


def test_sort_by_date_default_desc(transactions_unsorted):
    """reverse=True по умолчанию: новые сначала."""
    result = sort_by_date(transactions_unsorted)
    dates = [t["date"] for t in result]
    assert dates == sorted(dates, reverse=True)


def test_sort_by_date_ascending(transactions_unsorted):
    """reverse=False: старые сначала."""
    result = sort_by_date(transactions_unsorted, reverse=False)
    dates = [t["date"] for t in result]
    assert dates == sorted(dates)


def test_sort_by_date_stable_for_equal_dates(transactions_same_date):
    """Равные даты — исходный порядок сохраняется (sorted стабилен)."""
    result = sort_by_date(transactions_same_date)
    assert [t["id"] for t in result] == [1, 2, 3]


def test_sort_by_date_empty_list(empty_transactions):
    assert sort_by_date(empty_transactions) == []


def test_sort_by_date_single_item(transactions_missing_date):
    """Один элемент без date — ключ '' — не падает."""
    result = sort_by_date(transactions_missing_date)
    assert result == transactions_missing_date


def test_sort_by_date_missing_key_uses_empty_string(transactions_mixed_missing_fields):
    """
    Операции без 'date' получают ключ '' (item.get('date') or '').
    При reverse=True они оказываются в конце.
    """
    result = sort_by_date(transactions_mixed_missing_fields, reverse=True)
    # id=2 без date, id=3 без date — должны быть в конце
    ids = [t["id"] for t in result]
    assert ids[-2:] == [2, 3] or ids[-2:] == [3, 2]  # оба без date
    # элементы с датами — впереди
    assert set(ids[:2]) == {1, 4}


def test_sort_by_date_missing_key_ascending(transactions_mixed_missing_fields):
    """reverse=False: '' (без date) идёт первым."""
    result = sort_by_date(transactions_mixed_missing_fields, reverse=False)
    ids = [t["id"] for t in result]
    assert set(ids[:2]) == {2, 3}  # без дат — в начале
    assert set(ids[2:]) == {1, 4}  # с датами — в конце


def test_sort_by_date_does_not_mutate_input(transactions_unsorted):
    snapshot = [t.copy() for t in transactions_unsorted]
    sort_by_date(transactions_unsorted)
    assert transactions_unsorted == snapshot


# ============================================================
# Комбинация: filter + sort (интеграционный сценарий)
# ============================================================


def test_filter_then_sort(transactions_mixed):
    executed = filter_by_state(transactions_mixed, state="EXECUTED")
    ordered = sort_by_date(executed, reverse=True)
    assert all(t["state"] == "EXECUTED" for t in ordered)
    dates = [t["date"] for t in ordered]
    assert dates == sorted(dates, reverse=True)


@pytest.mark.parametrize("state", ["EXECUTED", "CANCELED", "PENDING", "UNKNOWN", ""])
def test_filter_by_state_various_states(transactions_mixed, state):
    result = filter_by_state(transactions_mixed, state=state)
    assert all(t["state"] == state for t in result)
