import random
import time
from concurrent.futures import ProcessPoolExecutor

N = 5_000_000
L, R = -1000, 1000


def process_part(part, l, r):
    total = 0
    mn = part[0]
    mx = part[0]
    count = 0
    for x in part:
        total += x
        if x < mn:
            mn = x
        if x > mx:
            mx = x
        if l <= x <= r:
            count += 1
    return total, mn, mx, count


def sequential(arr, l, r):
    return process_part(arr, l, r)


def parallel(arr, threads, l, r):
    size = (len(arr) + threads - 1) // threads
    parts = [arr[i:i + size] for i in range(0, len(arr), size)]

    with ProcessPoolExecutor(max_workers=threads) as ex:
        results = list(ex.map(process_part, parts,
                              [l] * len(parts), [r] * len(parts)))

    total = sum(res[0] for res in results)
    mn = min(res[1] for res in results)
    mx = max(res[2] for res in results)
    count = sum(res[3] for res in results)
    return total, mn, mx, count


if __name__ == "__main__":
    arr = [random.randint(-10_000, 10_000) for _ in range(N)]

    start = time.time()
    seq_result = sequential(arr, L, R)
    seq_time = time.time() - start
    print("Последовательно:", seq_result, f"{seq_time:.3f} c")

    for threads in (1, 2, 4, 8):
        start = time.time()
        result = parallel(arr, threads, L, R)
        t = time.time() - start
        ok = "совпадает" if result == seq_result else "НЕ совпадает"
        print(f"Потоков: {threads} , {result} , {t:.3f} c , {ok}")
