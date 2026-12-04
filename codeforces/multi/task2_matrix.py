import random
import time
from concurrent.futures import ProcessPoolExecutor


def create_matrix(n):
    return [[random.randint(0, 10) for _ in range(n)] for _ in range(n)]


def multiply_rows(A, B_t, start, end):
    result = []
    for i in range(start, end):
        row = []
        for col in B_t:
            s = 0
            for k in range(len(col)):
                s += A[i][k] * col[k]
            row.append(s)
        result.append(row)
    return result


def sequential(A, B):
    B_t = [list(c) for c in zip(*B)]
    return multiply_rows(A, B_t, 0, len(A))


def parallel(A, B, threads):
    n = len(A)
    B_t = [list(c) for c in zip(*B)]

    size = (n + threads - 1) // threads
    ranges = [(i, min(i + size, n)) for i in range(0, n, size)]

    with ProcessPoolExecutor(max_workers=threads) as ex:
        parts = list(ex.map(multiply_rows,
                            [A] * len(ranges), [B_t] * len(ranges),
                            [r[0] for r in ranges], [r[1] for r in ranges]))

    C = []
    for part in parts:
        C.extend(part)
    return C


if __name__ == "__main__":
    for n in (100, 300, 500):
        A = create_matrix(n)
        B = create_matrix(n)

        start = time.time()
        C_seq = sequential(A, B)
        print(f"\nN = {n}: последовательно {time.time() - start:.3f} c")

        for threads in (1, 2, 4, 8):
            start = time.time()
            C = parallel(A, B, threads)
            t = time.time() - start
            ok = "верно" if C == C_seq else "ОШИБКА"
            print(f"  потоков: {threads} , {t:.3f} c , {ok}")
