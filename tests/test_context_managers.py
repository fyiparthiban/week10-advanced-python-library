from my_advanced_lib.core.context_managers import SafeFile
import pytest


def test_safefile_reads_and_closes(tmp_path):
    p = tmp_path / "sample.txt"
    p.write_text("hello world")

    with SafeFile(str(p), "r") as f:
        data = f.read()
        assert data == "hello world"
        # file is still open inside the context
        assert not f.closed

    # after context the underlying file object should be closed
    assert f.closed


def test_safefile_propagates_exceptions(tmp_path):
    p = tmp_path / "sample.txt"
    p.write_text("x")

    with pytest.raises(ValueError):
        with SafeFile(str(p), "r") as f:
            raise ValueError("boom")
