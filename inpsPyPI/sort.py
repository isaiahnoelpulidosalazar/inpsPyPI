"""Sorting algorithms.

Uniform contract: every function returns a NEW sorted list and never mutates
the list passed in.
"""
from __future__ import annotations

import bisect
import heapq
import random
from functools import wraps
from itertools import pairwise  # Python >= 3.10 (matches requires-python)


def _returns_copy(func):
    """Run an in-place algorithm on a copy so the caller's list is untouched."""
    @wraps(func)
    def wrapper(arr):
        return func(list(arr))
    return wrapper


def _partition3(items, pivot):
    # One pass instead of three list-comprehension passes.
    left, mid, right = [], [], []
    for x in items:
        (left if x < pivot else right if x > pivot else mid).append(x)
    return left, mid, right


@_returns_copy
def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:  # early exit: O(n) on already-sorted input
            break
    return arr


@_returns_copy
def cocktail_shaker_sort(arr):
    n = len(arr)
    swapped = True
    start, end = 0, n - 1
    while swapped:
        swapped = False
        for i in range(start, end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
        end -= 1
        for i in range(end - 1, start - 1, -1):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        start += 1
    return arr


@_returns_copy
def odd_even_sort(arr):
    n = len(arr)
    is_sorted = False
    while not is_sorted:
        is_sorted = True
        for i in range(1, n - 1, 2):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                is_sorted = False
        for i in range(0, n - 1, 2):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                is_sorted = False
    return arr


@_returns_copy
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[min_idx] > arr[j]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


@_returns_copy
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


@_returns_copy
def shellsort(arr):
    n = len(arr)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2
    return arr


def quicksort(arr):
    if len(arr) <= 1:
        return list(arr)
    left, mid, right = _partition3(arr, arr[len(arr) // 2])
    return quicksort(left) + mid + quicksort(right)


def merge_sort(arr):
    if len(arr) <= 1:
        return list(arr)
    m = len(arr) // 2
    left, right = merge_sort(arr[:m]), merge_sort(arr[m:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if right[j] < left[i]:  # strict '<' on the right side => stable
            out.append(right[j])
            j += 1
        else:
            out.append(left[i])
            i += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def heapsort(arr):
    heap = list(arr)  # no longer turns the caller's list into a heap
    heapq.heapify(heap)
    pop = heapq.heappop
    return [pop(heap) for _ in range(len(heap))]


def introsort(arr):
    arr = list(arr)
    if len(arr) < 2:  # fixes log2(0) crash on []
        return arr
    max_depth = 2 * (len(arr).bit_length() - 1)  # exact 2*floor(log2 n), no floats

    def helper(items, depth):
        if len(items) <= 1:
            return items
        if depth == 0:
            return heapsort(items)  # guaranteed O(n log n) fallback
        pivot = sorted((items[0], items[len(items) // 2], items[-1]))[1]  # median-of-3
        left, mid, right = _partition3(items, pivot)
        return helper(left, depth - 1) + mid + helper(right, depth - 1)

    return helper(arr, max_depth)


def timsort(arr):
    return sorted(arr)


def _int_range_sort(arr):
    if not arr:
        return []
    lo, hi = min(arr), max(arr)
    counts = [0] * (hi - lo + 1)  # offset by min: negatives are handled correctly
    for x in arr:
        counts[x - lo] += 1
    out = []
    for offset, c in enumerate(counts):
        if c:
            out.extend([lo + offset] * c)
    return out


def counting_sort(arr):
    """Integers only. Memory is O(max - min)."""
    return _int_range_sort(arr)


def pigeonhole_sort(arr):
    """Integers only. Memory is O(max - min)."""
    return _int_range_sort(arr)


def bucket_sort_uniform(arr):
    n = len(arr)
    if n < 2:
        return list(arr)
    buckets = [[] for _ in range(n)]
    for x in arr:
        if not 0.0 <= x < 1.0:
            raise ValueError("bucket_sort_uniform requires values in [0.0, 1.0)")
        buckets[min(int(x * n), n - 1)].append(x)  # clamp guards float rounding
    return [x for b in buckets for x in sorted(b)]


def patience_sorting(arr):
    piles, tops = [], []  # tops maintained incrementally, not rebuilt per item
    for x in arr:
        i = bisect.bisect_left(tops, x)
        if i == len(piles):
            piles.append([x])
            tops.append(x)
        else:
            piles[i].append(x)
            tops[i] = x
    return list(heapq.merge(*(reversed(p) for p in piles)))


@_returns_copy
def bogosort(arr):
    """Educational only: expected O(n * n!) time. Never use on more than ~10 items."""
    while not all(a <= b for a, b in pairwise(arr)):
        random.shuffle(arr)
    return arr


def bead_sort(arr):
    if any(x < 0 for x in arr):
        raise ValueError("Bead sort for positive integers only")
    if not arr:
        return []
    n, m = len(arr), max(arr)
    col = [0] * m  # beads per column: O(m) memory instead of an n*m matrix
    for x in arr:
        for j in range(x):
            col[j] += 1
    out, j = [], 0
    for i in range(n):  # columns are non-increasing -> two-pointer scan
        need = n - i
        while j < m and col[j] >= need:
            j += 1
        out.append(j)
    return out
