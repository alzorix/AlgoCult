import time
from math import isqrt
from concurrent.futures import ProcessPoolExecutor

SEGMENT_SIZE = 100_000


def simple_sieve(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    if n >= 1:
        is_prime[1] = False
    for i in range(2, isqrt(n) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
    return [i for i in range(n + 1) if is_prime[i]]


def count_segment(low, high, primes):
    is_prime = [True] * (high - low + 1)
    for p in primes:
        if p * p > high:
            break
        start = max(p * p, ((low + p - 1) // p) * p)
        for j in range(start, high + 1, p):
            is_prime[j - low] = False
    return sum(is_prime)


def sequential(n):
    return len(simple_sieve(n))


def parallel(n, threads):
    primes = simple_sieve(isqrt(n))

    segments = []
    low = 2
    while low <= n:
        high = min(low + SEGMENT_SIZE - 1, n)
        segments.append((low, high))
        low = high + 1

    with ProcessPoolExecutor(max_workers=threads) as ex:
        counts = list(ex.map(count_segment,
                             [s[0] for s in segments],
                             [s[1] for s in segments],
                             [primes] * len(segments)))

    return sum(counts)

if __name__ == "__main__":
    for n in (1_000_000, 5_000_000, 10_000_000):
        start = time.time()
        seq = sequential(n)
        print(f"\nN = {n}: последовательно {seq} | {time.time() - start:.3f} c")

        for threads in (1, 2, 4, 8):
            start = time.time()
            res = parallel(n, threads)
            t = time.time() - start
            ok = "верно" if res == seq else "ОШИБКА"
            print(f"  потоков: {threads} , {res} , {t:.3f} c , {ok}")