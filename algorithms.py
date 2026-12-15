def binary_search(sorted_items, target):
    """Return the index of target in a sorted list, or -1 if it is not there."""
    low = 0
    high = len(sorted_items) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1



def merge_sort(items, key=None):
    """Return a new list sorted ascending by key(item); stable, input unchanged."""
    if key is None:
        key = lambda x: x

    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged



def find_duplicates(ids):
    """Return ids that appear more than once, each listed once, sorted A-Z."""
    seen = set()
    duplicates = set()
    for item in ids:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return sorted(duplicates)


def top_k_heaviest(parcels, k):
    """Return ids of the k heaviest parcels, heaviest first; ties -> smaller id first."""
    if k <= 0:
        return []
    ordered = sorted(parcels, key=lambda p: (-p[1], p[0]))
    return [parcel_id for parcel_id, _ in ordered[:k]]