from my_advanced_lib.core.generators import fibonacci, batch_generator

def test_fibonacci():
    fib = fibonacci()
    assert next(fib) == 0
    assert next(fib) == 1
    assert next(fib) == 1
    assert next(fib) == 2

def test_batch_generator():
    data = [1, 2, 3, 4, 5]
    batches = list(batch_generator(data, 2))
    assert batches == [[1, 2], [3, 4], [5]]

