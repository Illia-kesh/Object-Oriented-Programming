"""Task 10.5: lazy generators (nothing runs until you iterate)."""
from collections import deque
from itertools import islice, takewhile


def _require_positive(value, name):
    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
        raise ValueError(f"{name} must be a positive integer")


def take(iterable, n):
    """Yield at most the first n items without consuming more."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return
    for count, item in enumerate(iterable, start=1):
        yield item
        if count == n:
            return


def chunks(seq, n):
    """Yield lists of up to n items; the last may be shorter."""
    _require_positive(n, "n")
    iterator = iter(seq)
    chunk = list(islice(iterator, n))
    while chunk:
        yield chunk
        chunk = list(islice(iterator, n))


def windows(seq, k):
    """Yield every sliding window of k consecutive items as a tuple."""
    _require_positive(k, "k")
    iterator = iter(seq)
    window = deque(islice(iterator, k), maxlen=k)
    if len(window) < k:
        return
    yield tuple(window)
    for item in iterator:
        window.append(item)
        yield tuple(window)


def primes():
    """Yield prime numbers forever."""
    found = []
    candidate = 2
    while True:
        small = takewhile(lambda p: p * p <= candidate, found)
        if all(candidate % p for p in small):
            found.append(candidate)
            yield candidate
        candidate += 1


def main():
    """Print a few results from each generator."""
    print(list(take(primes(), 8)))
    print(list(chunks(range(7), 3)))
    print(list(windows("abcd", 2)))


if __name__ == "__main__":
    main()
