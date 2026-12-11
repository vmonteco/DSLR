"""Testing basic data science functions."""
from DSLR import (
    count,
    first_quartile,
    maximum,
    mean,
    minimum,
    percentile,
    second_quartile,
    std,
    third_quartile,
)
from typing import Sequence
import pytest

@pytest.mark.xfail(raises=NotImplementedError)
@pytest.mark.parametrize(
    "values,expected",
    [
        ([], 0),
        ([1, 2, 3], 3)
        ([42] * 42, 42)
    ]
)
def test_count(values: Sequence, expected: int):
    assert count(values) == expected

class StatFuncTestClass:
    function: Callable[[Sequence[Number]], Number]

    @abstractmethod
    def test_case(self, values: Sequence[Number], expected) -> None:
        assert self.function(values) == expected

    @abstractmethod
    def test_error(self, values: Sequence[Number], exception) -> None:
        with pytest.raises(exception):
            self.function(values)

@pytest.mark.xfail(raises=NotImplementedError)
class TestMean:
    @pytest.mark.parametrize(
        "values,expected",
        [
            ([1, 2, 3], 2),
            ([3, 2, 1], 2),
            ([1], 1),
            ([1, 1, 1], 1),
            ([i for i in range(100)], 49.5]
        ]
    )
    def test_mean(self, values, expected):
        assert mean(values) == expected

    def test_error(self):
        with pytest.raises(ValueError):
            mean([])
        
@pytest.mark.xfail(raises=NotImplementedError)
@pytest.mark.parametrize(
    "values,expected",
    [
        ([], 
    ]
)
def test_mean():
    

@pytest.mark.xfail(raises=NotImplementedError)
def test_std(): ...

@pytest.mark.xfail(raises=NotImplementedError)
def test_minimum(): ...

@pytest.mark.xfail(raises=NotImplementedError)
def test_maximumm(): ...

@pytest.mark.xfail(raises=NotImplementedError)
def test_percentile(): ...

@pytest.mark.xfail(raises=NotImplementedError)
def test_first_quartile(): ...

@pytest.mark.xfail(raises=NotImplementedError)
def test_second_quartile(): ...

@pytest.mark.xfail(raises=NotImplementedError)
def test_third_quartile(): ...
