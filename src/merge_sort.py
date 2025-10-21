from typing import List, Tuple

def _merge_segment(a, left, mid, right, trace):
    comparisons = 0
    assignments = 0

    n1 = mid - left
    n2 = right - mid

    result = [0] * (right - left)
    assignments += (right - left) 

    it1 = 0
    it2 = 0
    assignments += 2 

    if trace:
        L = a[left:mid]
        R = a[mid:right]
        print(f"Об'єднуємо підмасиви: a[{left}:{mid}] ({L}) і a[{mid}:{right}] ({R})")

    while left + it1 < mid and mid + it2 < right:
        comparisons += 1
        if a[left + it1] < a[mid + it2]:
            result[it1 + it2] = a[left + it1]
            it1 += 1
            assignments += 2 
            if trace:
                print(f"Порівняння: {a[left + it1 - 1]} < {a[mid + it2]} -> True")
        else:
            result[it1 + it2] = a[mid + it2]
            it2 += 1
            assignments += 2
            if trace:
                print(f"Порівняння: {a[left + it1]} < {a[mid + it2 - 1]} -> False")

    while left + it1 < mid:
        result[it1 + it2] = a[left + it1]
        it1 += 1
        assignments += 2

    while mid + it2 < right:
        result[it1 + it2] = a[mid + it2]
        it2 += 1
        assignments += 2

    for i in range(it1 + it2):
        a[left + i] = result[i]
        assignments += 1

    if trace:
        print("Масив після об'єднання:", a)

    return comparisons, assignments


def merge_sort_iterative(src: List[int], trace: bool = False) -> Tuple[List[int], int, int]:
    a = src[:]
    n = len(a)
    comparisons = 0
    assignments = 0
    size = 1

    if trace:
        print("--- ІТЕРАТИВНА ВЕРСІЯ ---")
        print("Початковий масив:", a)

    while size < n:
        left = 0
        while left < n - size:
            mid = left + size
            right = min(left + 2 * size, n)
            c, s = _merge_segment(a, left, mid, right, trace)
            comparisons += c
            assignments += s
            left += 2 * size
        size *= 2

    if trace:
        print("Фінальний відсортований список:", a)
        print(f"Загальна кількість порівнянь: {comparisons}")
        print(f"Загальна кількість присвоювань: {assignments}")

    return a, comparisons, assignments

def _merge_lists(left: List[int], right: List[int]) -> Tuple[List[int], int, int]:
    out: List[int] = []
    i = j = 0
    comparisons = 0
    assignments = 0

    while i < len(left) and j < len(right):
        comparisons += 1
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
        assignments += 1  
    while i < len(left):
        out.append(left[i])
        i += 1
        assignments += 1

    while j < len(right):
        out.append(right[j])
        j += 1
        assignments += 1

    return out, comparisons, assignments


def merge_sort_recursive(src: List[int], trace: bool = False) -> Tuple[List[int], int, int, int]:
    comparisons = 0
    assignments = 0
    recursive_calls = 0

    def _ms(arr: List[int], depth: int) -> List[int]:
        nonlocal comparisons, assignments, recursive_calls
        if trace:
            print("  " * depth + f"Розділяємо масив: {arr}")
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        recursive_calls += 2  
        left = _ms(arr[:mid], depth + 1)
        right = _ms(arr[mid:], depth + 1)
        merged, c, a = _merge_lists(left, right)
        comparisons += c
        assignments += a
        if trace:
            print("  " * depth + f"Злиття завершено. Результат: {merged}")
        return merged

    res = _ms(src[:], 0)
    if trace:
        print("Фінальний відсортований список:", res)
        print(f"Загальна кількість порівнянь: {comparisons}")
        print(f"Загальна кількість присвоювань: {assignments}")
        print(f"Загальна кількість рекурсивних викликів: {recursive_calls}")

    return res, comparisons, assignments, recursive_calls
