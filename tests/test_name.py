from pathlib import Path
from src.name import extract_names, separate_names, save_sorted_to_file

# ============================================================
# extract_names
# ============================================================


def test_extract_names_cleans_lines(names_data_dir) -> None:
    result = extract_names("names.txt", base_dir=str(names_data_dir / "data"))
    assert isinstance(result, list)
    assert all(item == item.strip() for item in result)  # без пробелов по краям
    assert "" not in result
    assert any("Иван" in item for item in result)
    assert any("Petr" in item for item in result)


def test_extract_names_skips_empty_lines(names_data_dir) -> None:
    """Пустая строка и строка из цифр не попадают в результат."""
    result = extract_names("names.txt", base_dir=str(names_data_dir / "data"))
    for item in result:
        assert item.strip() != ""
        assert not item.isdigit()


def test_extract_names_empty_file(empty_names_file) -> None:
    result = extract_names("names.txt", base_dir=str(empty_names_file))
    assert result == []


def test_extract_names_missing_file_returns_empty(tmp_path, missing_file_path) -> None:
    result = extract_names(missing_file_path, base_dir=str(tmp_path))
    assert result == []


def test_extract_names_does_not_change_cwd(names_data_dir) -> None:
    """Регрессия: функция не должна менять рабочую директорию."""
    import os

    cwd_before = os.getcwd()
    extract_names("names.txt", base_dir=str(names_data_dir / "data"))
    assert os.getcwd() == cwd_before


def test_extract_names_default_base_dir_uses_module_data(names_data_dir, monkeypatch) -> None:
    """Без base_dir функция ищет data/ рядом с __file__."""
    import src.name as name_module

    monkeypatch.setattr(name_module, "__file__", str(names_data_dir / "name.py"))
    result = extract_names("names.txt")
    assert any("Иван" in item for item in result)


# ============================================================
# separate_names
# ============================================================


def test_separate_names_splits_by_alphabet(mixed_names) -> None:
    ru, en = separate_names(mixed_names)
    assert "Иван" in ru and "Анна" in ru and "Пётр" in ru and "Ёлка" in ru
    assert "John" in en and "Mary" in en
    assert "123" not in ru and "123" not in en
    assert "" not in ru and "" not in en


def test_separate_names_russian_only(russian_only):
    ru, en = separate_names(russian_only)
    assert ru == russian_only
    assert en == []


def test_separate_names_english_only(english_only) -> None:
    ru, en = separate_names(english_only)
    assert ru == []
    assert en == english_only


def test_separate_names_empty_list():
    ru, en = separate_names([])
    assert ru == [] and en == []


def test_separate_names_yo_letter() -> None:
    """'Ё' — кириллица, попадает в русские."""
    ru, en = separate_names(["Ёжик", "Yozh"])
    assert "Ёжик" in ru
    assert "Yozh" in en


def test_separate_names_mixed_word_with_both_alphabets() -> None:
    """Слово с кириллицей И латиницей уходит в русские (приоритет кириллицы)."""
    ru, en = separate_names(["ИванJohn"])
    assert "ИванJohn" in ru
    assert en == []


# ============================================================
# save_sorted_to_file
# ============================================================


def test_save_sorted_creates_file_and_sorts(tmp_path, unsorted_names, sorted_names_expected) -> None:
    result = save_sorted_to_file(unsorted_names, "out.txt", base_dir=str(tmp_path))
    assert result == sorted_names_expected
    path = tmp_path / "data" / "out.txt"
    assert path.exists()
    assert path.read_text(encoding="utf-8").splitlines() == sorted_names_expected


def test_save_sorted_creates_data_dir_if_missing(tmp_path, english_only) -> None:
    """Регрессия: data/ создаётся, даже если её не было."""
    assert not (tmp_path / "data").exists()
    save_sorted_to_file(english_only, "en.txt", base_dir=str(tmp_path))
    assert (tmp_path / "data").exists()
    assert (tmp_path / "data" / "en.txt").exists()


def test_save_sorted_empty_list(tmp_path):
    save_sorted_to_file([], "empty.txt", base_dir=str(tmp_path))
    assert (tmp_path / "data" / "empty.txt").read_text(encoding="utf-8") == ""


def test_save_sorted_case_insensitive(tmp_path) -> None:
    names = ["иван", "Анна", "пётр", "Борис"]
    result = save_sorted_to_file(names, "case.txt", base_dir=str(tmp_path))
    assert result == ["Анна", "Борис", "иван", "пётр"]


def test_save_sorted_one_name_per_line(tmp_path) -> None:
    save_sorted_to_file(["a", "b", "c"], "lines.txt", base_dir=str(tmp_path))
    content = (tmp_path / "data" / "lines.txt").read_text(encoding="utf-8")
    assert content == "a\nb\nc\n"


def test_save_sorted_does_not_change_cwd(tmp_path, english_only) -> None:
    import os

    cwd_before = os.getcwd()
    save_sorted_to_file(english_only, "x.txt", base_dir=str(tmp_path))
    assert os.getcwd() == cwd_before


def test_save_sorted_default_base_dir_uses_module_dir(tmp_path, monkeypatch, english_only) -> None:
    """Без base_dir пишет data/ рядом с __file__."""
    import src.name as name_module

    monkeypatch.setattr(name_module, "__file__", str(tmp_path / "name.py"))
    save_sorted_to_file(english_only, "en.txt")
    assert (tmp_path / "data" / "en.txt").exists()
