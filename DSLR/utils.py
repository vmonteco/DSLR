"""Basic data science functions."""

from numbers import Number
from typing import Sequence


def count(values: Sequence) -> int:
    """Return number of values."""
    raise NotImplementedError()


def mean(values: Sequence[Number]) -> Number:
    """Return mean of values."""
    raise NotImplementedError()


def maximum(values: Sequence[Number]) -> Number:
    """Return maximum of values."""
    raise NotImplementedError()


def minimum(values: Sequence[Number]) -> Number:
    """Return minimum of values."""
    raise NotImplementedError()


def std(values: Sequence[Number]) -> Number:
    """Return standard deviation of values."""
    raise NotImplementedError()


def percentile(values: Sequence[Number], n: int) -> Number:
    """Return percentile n of values."""
    raise NotImplementedError()


def first_quartile(values: Sequence[Number]) -> Number:
    """Return first quartile of values."""
    raise NotImplementedError()


def second_quartile(values: Sequence[Number]) -> Number:
    """Return second quartile of values."""
    raise NotImplementedError()


def third_quartile(values: Sequence[Number]) -> Number:
    """Return third quartile of values."""
    raise NotImplementedError()
