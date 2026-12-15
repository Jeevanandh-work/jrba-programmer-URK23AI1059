# Complexity of algorithms.py

| Function | Time | Space | Reason |
|---|---|---|---|
| binary_search | O(log n) | O(1) | Each loop discards half of the search range; only a few index variables are stored. |
| merge_sort | O(n log n) | O(n) | About log n levels of splitting, each level merges n items; merged lists need extra memory. |
| find_duplicates | O(n) | O(n) | One pass over the ids with set lookups (O(1) each); two sets can hold up to n ids. (Sorting the few duplicates at the end is O(d log d), where d is the number of duplicates and d <= n.) |
| top_k_heaviest | O(n log n) | O(n) | Sorts all n parcels, then slices k; the sorted copy needs n items. |
| shortest_route | O((V + E) log V) | O(V + E) | Each road can push one entry onto the heap (a push or pop costs log V); the graph, distances, visited set and heap all grow with towns and roads. |