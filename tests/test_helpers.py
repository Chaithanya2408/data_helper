import pytest

from data_helper import (
    calculate_average,
    clean_text,
    filter_by_threshold,
    normalize_min_max,
    remove_duplicates,
)


def test_clean_text_removes_extra_spaces():
    assert clean_text("  Hello   data   world  ") == "Hello data world"


def test_clean_text_rejects_non_string():
    with pytest.raises(TypeError):
        clean_text(123)


def test_remove_duplicates_preserves_order():
    assert remove_duplicates([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_calculate_average_returns_mean():
    assert calculate_average([10, 20, 30]) == 20


def test_calculate_average_rejects_empty_input():
    with pytest.raises(ValueError):
        calculate_average([])


def test_filter_by_threshold():
    assert filter_by_threshold([2, 5, 7, 1], 5) == [5, 7]


def test_normalize_min_max():
    assert normalize_min_max([10, 20, 30]) == [0.0, 0.5, 1.0]


def test_normalize_min_max_handles_equal_values():
    assert normalize_min_max([4, 4, 4]) == [0.0, 0.0, 0.0]


def test_normalize_min_max_rejects_empty_input():
    with pytest.raises(ValueError):
        normalize_min_max([])
