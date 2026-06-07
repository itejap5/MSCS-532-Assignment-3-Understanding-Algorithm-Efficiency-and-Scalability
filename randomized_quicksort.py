import random


def randomized_quicksort(arr):
    if len(arr) <= 1:
        return arr

    pivot_index = random.randint(0, len(arr) - 1)
    pivot = arr[pivot_index]

    less = []
    equal = []
    greater = []

    for value in arr:
        if value < pivot:
            less.append(value)
        elif value == pivot:
            equal.append(value)
        else:
            greater.append(value)

    return randomized_quicksort(less) + equal + randomized_quicksort(greater)


def deterministic_quicksort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    less = []
    equal = []
    greater = []

    for value in arr:
        if value < pivot:
            less.append(value)
        elif value == pivot:
            equal.append(value)
        else:
            greater.append(value)

    return deterministic_quicksort(less) + equal + deterministic_quicksort(greater)