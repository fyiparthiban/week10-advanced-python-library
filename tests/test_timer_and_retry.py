import pytest
from my_advanced_lib.core.decorators import timer, retry, RetryError


def test_timer_decorator_prints_and_returns(capsys):
    @timer
    def add(a, b):
        return a + b

    result = add(2, 3)
    captured = capsys.readouterr()
    assert result == 5
    assert "add took" in captured.out


def test_retry_success_monkeypatched_sleep(monkeypatch):
    calls = {"count": 0}

    def fake_sleep(s):
        calls["count"] += 1

    monkeypatch.setattr("my_advanced_lib.core.decorators.time.sleep", fake_sleep)

    @retry(max_attempts=3)
    def flaky():
        calls.setdefault("tries", 0)
        calls["tries"] += 1
        if calls["tries"] < 2:
            raise ValueError("fail")
        return "ok"

    assert flaky() == "ok"
    # sleep should have been called once for the failed attempt
    assert calls["count"] == 1


def test_retry_failure_raises_and_preserves_cause(monkeypatch):
    sleep_calls = {"count": 0}
    monkeypatch.setattr("my_advanced_lib.core.decorators.time.sleep", lambda s: sleep_calls.update(count=sleep_calls.get("count", 0) + 1))

    @retry(max_attempts=2)
    def always_fail():
        raise RuntimeError("fatal")

    with pytest.raises(RetryError) as excinfo:
        always_fail()

    # ensure that sleep was called for each retry attempt
    assert sleep_calls.get("count", 0) >= 1
    # the RetryError should have the original exception as __cause__
    assert isinstance(excinfo.value.__cause__, RuntimeError)
