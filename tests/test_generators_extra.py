from itertools import islice
from my_advanced_lib.core.generators import fibonacci, batch_generator


def test_fibonacci_first_10():
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    got = list(islice(fibonacci(), 10))
    assert got == expected


def test_batch_generator_various_sizes():
    data = [1, 2, 3]
    assert list(batch_generator(data, 1)) == [[1], [2], [3]]
    assert list(batch_generator(data, 2)) == [[1, 2], [3]]
    assert list(batch_generator(data, 10)) == [[1, 2, 3]]
    assert list(batch_generator([], 3)) == []
