from typing import Iterator

def fibonacci() -> Iterator[int]:
    """
    Infinite Fibonacci generator.
    """
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

def batch_generator(data, batch_size: int):
    """
    Yield data in fixed-size batches.
    """
    batch = []
    for item in data:
        batch.append(item)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch
