from typing import List
import argparse

from .merge_sort import merge_sort_iterative, merge_sort_recursive
from .quicksort_hoare import quicksort_hoare

VARIANT_16: List[int] = [54, 65, 7, 33, 86, 29, 11, 91, 12]

def main() -> None:
    parser = argparse.ArgumentParser(
        description="ЛР2: логарифмічні алгоритми сортування (вар.16)"
    )
    parser.add_argument(
        "--algo",
        choices=["merge-iter", "merge-rec", "quick"],
        required=True,
        help="Який алгоритм запустити: ітеративний merge, рекурсивний merge або quicksort (Хоара)",
    )
    parser.add_argument(
        "--mode",
        choices=["simple", "trace"],
        default="simple",
        help="Рівень виводу: simple (підсумок) або trace (повна трасировка)",
    )
    parser.add_argument(
        "--trace",
        action="store_true",
        help="Старий спосіб вмикання трасування (еквівалент --mode trace)",
    )

    args = parser.parse_args()

    trace = args.trace or (args.mode == "trace")

    data = VARIANT_16
    print(f"Початковий список: {data}\n")

    if args.algo == "merge-iter":
        sorted_list, comps, assigns = merge_sort_iterative(data, trace=trace)
        print("Ітеративне сортування злиттям виконано!")

        print("\n Результати:")
        print(f"Відсортований список: {sorted_list}")
        print(f"Порівнянь: {comps}")
        print(f"Присвоювань: {assigns}")

    elif args.algo == "merge-rec":
        sorted_list, comps, assigns, rec_calls = merge_sort_recursive(data, trace=trace)
        print(" Рекурсивне сортування злиттям виконано!")

        print(" Результати:")
        print(f"Відсортований список: {sorted_list}")
        print(f"Порівнянь: {comps}")
        print(f"Присвоювань: {assigns}")
        print(f"Рекурсивних викликів: {rec_calls}")

    else: 
        sorted_list, comps, assigns, rec_calls = quicksort_hoare(data, trace=trace)
        print(" Швидке сортування (Хоара) виконано!")

        print("\n Результати:")
        print(f"Відсортований список: {sorted_list}")
        print(f"Порівнянь: {comps}")
        print(f"Присвоювань: {assigns}")
        print(f"Рекурсивних викликів: {rec_calls}")

if __name__ == "__main__":
    main()
