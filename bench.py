import random
import time

from algorithms import binary_search

SIZES = [1_000, 10_000, 100_000, 1_000_000]
LOOKUPS = 500


def time_it(func):
    """Return how many seconds func takes to run once."""
    start = time.perf_counter()
    func()
    return time.perf_counter() - start


def main():
    print(f"{'n':>10} | {'x in list (s)':>14} | {'binary_search (s)':>18} | {'x in set (s)':>13}")
    print("-" * 65)
    for n in SIZES:
        items = list(range(n))                 # already sorted
        items_set = set(items)
        targets = [random.randrange(n) for _ in range(LOOKUPS)]

        def run_list():
            for x in targets:
                x in items

        def run_binary():
            for x in targets:
                binary_search(items, x)

        def run_set():
            for x in targets:
                x in items_set

        t_list = time_it(run_list)
        t_bin = time_it(run_binary)
        t_set = time_it(run_set)
        print(f"{n:>10} | {t_list:>14.6f} | {t_bin:>18.6f} | {t_set:>13.6f}")


if __name__ == "__main__":
    main()