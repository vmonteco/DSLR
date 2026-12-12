"""Testing basic data science functions."""

from numbers import Number
from typing import Callable, Sequence

import pytest

from dslr import count


@pytest.mark.xfail(raises=NotImplementedError)
@pytest.mark.parametrize(
    "values,expected",
    [
        ([], 0),
        ([1, 2, 3], 3),
        ([42] * 42, 42),
    ],
)
def test_count(values: Sequence, expected: int):
    """Testing count function."""
    assert count(values) == expected


class StatFuncTestClass:
    """Base test class for statistic functions."""

    function: Callable[[Sequence[Number]], Number]

    def test_case(self, values: Sequence[Number], expected) -> None:
        """Run test case with values and expedted return."""
        assert self.function(values) == expected

    def test_error(self, values: Sequence[Number], exception) -> None:
        """Run error test case."""
        with pytest.raises(exception):
            self.function(values)


# @pytest.mark.xfail(raises=NotImplementedError)
# class TestMean:
#     @pytest.mark.parametrize(
#         "values,expected",
#         [
#             ([1, 2, 3], 2),
#             ([3, 2, 1], 2),
#             ([1], 1),
#             ([1, 1, 1], 1),
#             ([i for i in range(100)], 49.5),
#         ],
#     )
#     def test_mean(self, values, expected):
#         assert mean(values) == expected

#     def test_error(self):
#         with pytest.raises(ValueError):
#             mean([])


@pytest.mark.xfail(raises=NotImplementedError)
def test_std():
    """Tests for standard deviation function std."""


@pytest.mark.xfail(raises=NotImplementedError)
def test_minimum():
    """Tests for minimum function."""


@pytest.mark.xfail(raises=NotImplementedError)
def test_maximumm():
    """Tests for maximum function."""


@pytest.mark.xfail(raises=NotImplementedError)
def test_percentile():
    """Tests for percentile function."""


@pytest.mark.xfail(raises=NotImplementedError)
def test_first_quartile():
    """Tests for first_quartile function."""


@pytest.mark.xfail(raises=NotImplementedError)
def test_second_quartile():
    """Tests for second_quartile function."""


@pytest.mark.xfail(raises=NotImplementedError)
def test_third_quartile():
    """Tests for third_quartile function."""
