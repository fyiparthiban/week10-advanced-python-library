import pytest
from my_advanced_lib.core.decorators import retry, RetryError

def test_retry_success():
    count = {"x": 0}

    @retry(max_attempts=3)
    def func():
        count["x"] += 1
        if count["x"] < 2:
            raise ValueError
        return "ok"

    assert func() == "ok"

def test_retry_failure():
    @retry(max_attempts=2)
    def func():
        raise ValueError

    with pytest.raises(RetryError):
        func()

