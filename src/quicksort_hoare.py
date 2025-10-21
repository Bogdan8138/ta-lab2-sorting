from typing import List, Tuple

def _partition(a: List[int], l: int, r: int, trace: bool,
               counters: dict) -> int:
    pivot = a[l]
    i = l - 1
    j = r + 1
    counters["assignments"] += 3  

    if trace:
        print(f"Вибираємо опорний елемент (pivot): {pivot}")

    while True:
        i += 1
        counters["assignments"] += 1
        while a[i] < pivot:
            counters["comparisons"] += 1
            i += 1
            counters["assignments"] += 1
        counters["comparisons"] += 1  

        j -= 1
        counters["assignments"] += 1
        while a[j] > pivot:
            counters["comparisons"] += 1
            j -= 1
            counters["assignments"] += 1
        counters["comparisons"] += 1  

        if i >= j:
            counters["comparisons"] += 1 
            if trace:
                print("Індекси перетнулися. Поділ завершено. Повертаємо j=", j)
            return j

        if trace:
            print(f"Поточні індекси: i = {i}, j = {j}. Обмінюємо a[{i}] ({a[i]}) і a[{j}] ({a[j]}).")
        a[i], a[j] = a[j], a[i]
        counters["assignments"] += 3 


def quicksort_hoare(a: List[int], trace: bool = False) -> Tuple[List[int], int, int, int]:
    arr = a[:]
    counters = {"comparisons": 0, "assignments": 0}
    recursive_calls = 0

    def _qs(l: int, r: int, depth: int) -> None:
        nonlocal recursive_calls
        if l < r:
            q = _partition(arr, l, r, trace, counters)
            if trace:
                print(f"Quicksort виклик: масив = {arr}, l = {l}, r = {q}")
                print(f"Quicksort виклик: масив = {arr}, l = {q+1}, r = {r}")
            recursive_calls += 2
            _qs(l, q, depth + 1)
            _qs(q + 1, r, depth + 1)

    _qs(0, len(arr) - 1, 0)

    if trace:
        print("Фінальний відсортований список:", arr)
        print("Загальна кількість порівнянь:", counters["comparisons"])
        print("Загальна кількість присвоювань:", counters["assignments"])
        print("Загальна кількість рекурсивних викликів:", recursive_calls)

    return arr, counters["comparisons"], counters["assignments"], recursive_calls
