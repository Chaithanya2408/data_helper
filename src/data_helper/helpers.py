"""Small, reusable helpers for cleaning and working with simple datasets."""

from collections.abc import Iterable, Sequence
from typing import TypeVar

T = TypeVar("T")


def clean_text(value: str) -> str:
    """Remove surrounding whitespace and collapse repeated internal spaces."""
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    return " ".join(value.strip().split())


def remove_duplicates(items: Iterable[T]) -> list[T]:
    """Return unique items in their original order."""
    return list(dict.fromkeys(items))


def calculate_average(values: Sequence[float]) -> float:
    """Return the arithmetic mean; raise ValueError for an empty sequence."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


def filter_by_threshold(values: Iterable[float], threshold: float) -> list[float]:
    """Return values greater than or equal to the given threshold."""
    return [value for value in values if value >= threshold]


def normalize_min_max(values: Sequence[float]) -> list[float]:
    """Scale values to the range 0..1 using min-max normalization.

    If all values are equal, return zeros because the range is zero.
    """
    if not values:
        raise ValueError("values must not be empty")
    minimum = min(values)
    maximum = max(values)
    value_range = maximum - minimum
    if value_range == 0:
        return [0.0 for _ in values]
    return [(value - minimum) / value_range for value in values]
