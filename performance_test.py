import random
import time
from randomized_quicksort import randomized_quicksort, deterministic_quicksort


def measure_time(sort_function, data):
    start = time.perf_counter()
    sort_function(data.copy())
    end = time.perf_counter()
    return end - start


def run_tests():
    sizes = [1000, 5000, 10000]

    for size in sizes:
        print(f"\nDataset Size: {size}")

        datasets = {
            "Random": random.sample(range(size * 2), size),
            "Sorted": list(range(size)),
            "Reverse Sorted": list(range(size, 0, -1)),
            "Repeated Elements": [random.choice([1, 2, 3, 4, 5]) for _ in range(size)]
        }

        for name, data in datasets.items():
            randomized_time = measure_time(randomized_quicksort, data)
            deterministic_time = measure_time(deterministic_quicksort, data)

            print(f"\nDataset Type: {name}")
            print(f"Randomized Quicksort Time: {randomized_time:.6f} seconds")
            print(f"Deterministic Quicksort Time: {deterministic_time:.6f} seconds")


if __name__ == "__main__":
    run_tests()