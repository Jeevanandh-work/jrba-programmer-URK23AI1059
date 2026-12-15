import heapq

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


def build_graph(rows):
    """Build a two-way road graph: {town: {neighbour: km}}."""
    graph = {}
    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})[town_b] = km
        graph.setdefault(town_b, {})[town_a] = km
    return graph


def shortest_route(graph, start, end):
    """Return (total_km, [towns]) of the shortest route using Dijkstra, or (None, [])."""
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")
    if end not in graph:
        raise ValueError(f"Unknown town: {end}")
    if start == end:
        return (0, [start])

    dist = {start: 0}
    previous = {}
    heap = [(0, start)]
    visited = set()

    while heap:
        d, town = heapq.heappop(heap)
        if town in visited:
            continue
        visited.add(town)
        if town == end:
            break
        for neighbour, km in graph[town].items():
            new_d = d + km
            if neighbour not in dist or new_d < dist[neighbour]:
                dist[neighbour] = new_d
                previous[neighbour] = town
                heapq.heappush(heap, (new_d, neighbour))

    if end not in dist:
        return (None, [])

    path = [end]
    while path[-1] != start:
        path.append(previous[path[-1]])
    path.reverse()
    return (dist[end], path)