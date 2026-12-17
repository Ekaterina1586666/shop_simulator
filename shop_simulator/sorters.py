from product import Product


def _get_key_value(product: Product, criterion: str):
    """Возвращает значение выбранного критерия сортировки."""
    if criterion == "price":
        return product.price
    elif criterion == "weight":
        return product.weight
    elif criterion == "category":
        return product.category.lower()
    raise ValueError(f"Неизвестный критерий сортировки: {criterion}")


def _should_swap(val_a, val_b, ascending: bool) -> bool:
    """Определяет необходимость перестановки в зависимости от порядка."""
    return val_a > val_b if ascending else val_a < val_b


def _format_step(items: list[Product], criterion: str) -> str:
    """Формирует компактную строку состояния корзины для визуализации шага."""
    parts = []
    for p in items:
        val = getattr(p, criterion)
        val_str = f"{val:.2f}" if isinstance(val, float) else str(val)
        parts.append(f"{p.name} ({val_str})")
    return " -> ".join(parts)


# 1. Пузырьковая сортировка (Bubble Sort)
def bubble_sort(items: list[Product], criterion: str = "price", ascending: bool = True, show_steps: bool = False) -> list[Product]:
    arr = items.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            val_a = _get_key_value(arr[j], criterion)
            val_b = _get_key_value(arr[j + 1], criterion)
            if _should_swap(val_a, val_b, ascending):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if show_steps:
            print(f"  [Bubble Sort | проход {i + 1}]: {_format_step(arr, criterion)}")
        if not swapped:
            break
    return arr


# 2. Сортировка вставками (Insertion Sort)
def insertion_sort(items: list[Product], criterion: str = "price", ascending: bool = True, show_steps: bool = False) -> list[Product]:
    arr = items.copy()
    for i in range(1, len(arr)):
        current_item = arr[i]
        current_val = _get_key_value(current_item, criterion)
        j = i - 1
        while j >= 0 and _should_swap(_get_key_value(arr[j], criterion), current_val, ascending):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current_item
        if show_steps:
            print(f"  [Insertion Sort | шаг {i}]: {_format_step(arr, criterion)}")
    return arr


# 3. Быстрая сортировка (Quick Sort)
def quick_sort(items: list[Product], criterion: str = "price", ascending: bool = True, show_steps: bool = False, _depth: int = 0) -> list[Product]:
    if len(items) <= 1:
        return items.copy()

    pivot_item = items[len(items) // 2]
    pivot_val = _get_key_value(pivot_item, criterion)

    left, middle, right = [], [], []
    for item in items:
        val = _get_key_value(item, criterion)
        if val == pivot_val:
            middle.append(item)
        elif (val < pivot_val and ascending) or (val > pivot_val and not ascending):
            left.append(item)
        else:
            right.append(item)

    if show_steps:
        indent = "  " * (_depth + 1)
        print(f"{indent}[Quick Sort | опорный: {pivot_item.name} ({pivot_val})]: лево={len(left)}, центр={len(middle)}, право={len(right)}")

    return (
        quick_sort(left, criterion, ascending, show_steps, _depth + 1)
        + middle
        + quick_sort(right, criterion, ascending, show_steps, _depth + 1)
    )


# 4. Сортировка слиянием (Merge Sort)
def merge_sort(items: list[Product], criterion: str = "price", ascending: bool = True, show_steps: bool = False) -> list[Product]:
    if len(items) <= 1:
        return items.copy()

    mid = len(items) // 2
    left_sorted = merge_sort(items[:mid], criterion, ascending, show_steps)
    right_sorted = merge_sort(items[mid:], criterion, ascending, show_steps)

    merged = []
    i = j = 0
    while i < len(left_sorted) and j < len(right_sorted):
        val_l = _get_key_value(left_sorted[i], criterion)
        val_r = _get_key_value(right_sorted[j], criterion)
        if not _should_swap(val_l, val_r, ascending):
            merged.append(left_sorted[i])
            i += 1
        else:
            merged.append(right_sorted[j])
            j += 1

    merged.extend(left_sorted[i:])
    merged.extend(right_sorted[j:])

    if show_steps:
        print(f"  [Merge Sort | слияние]: {_format_step(merged, criterion)}")

    return merged
