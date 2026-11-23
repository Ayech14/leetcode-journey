# 981. Time Based Key-Value Store

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Hash Map + Binary Search (Design)**

## 📌 Problem

Design a key-value store where **the same key can hold different values at different timestamps**.

- `set(key, value, timestamp)` stores `value` for `key` at `timestamp`.
- `get(key, timestamp)` returns the value stored with the **largest timestamp that is not greater than** the requested one, or `""` if there is none.

For example:

```text
set("foo", "bar", 1)
get("foo", 1)  → "bar"
get("foo", 3)  → "bar"    (nothing was stored at 2 or 3, so the latest earlier value wins)
set("foo", "bar2", 4)
get("foo", 4)  → "bar2"
get("foo", 5)  → "bar2"
get("foo", 0)  → ""       (nothing was stored yet)
```

The problem also promises that the timestamps passed to `set` are **strictly increasing**.

## 💡 Approach

We keep a dictionary that maps each key to a list of `(timestamp, value)` pairs:

```text
key → [(timestamp₁, value₁), (timestamp₂, value₂), ...]
```

**`set`** simply appends the new pair to the key's list. Because timestamps only ever increase, every list is automatically **sorted by timestamp**, so we never have to sort anything.

**`get`** has to find the last pair whose timestamp is `<=` the requested timestamp. A sorted list is exactly what binary search needs:

1. Look up the key's list (use an empty list if the key is unknown).
2. Set `left = 0`, `right = len(list) - 1` and `result = ""`.
3. While `left <= right`, look at the middle pair:
   - If its timestamp is `<=` the requested timestamp, it is a **valid candidate**. Save its value in `result`, then search the right half (`left = mid + 1`) in case there is a later valid pair.
   - Otherwise its timestamp is too large, so search the left half (`right = mid - 1`).
4. Return `result`. It is still `""` if no pair was ever valid.

For example, with the pairs `[(1, "bar"), (4, "bar2")]` and `get("foo", 3)`:

```text
mid = 0 → timestamp 1 <= 3 → result = "bar", search right
mid = 1 → timestamp 4 >  3 → search left
left > right → return "bar"
```

## 🔎 Why Not Just Scan the List?

A loop from the end would also work, but in the worst case it looks at every stored value for the key, which is `O(n)` per `get`. With up to `2 * 10^5` calls, that can be too slow.

Binary search only needs about `log n` comparisons. The sorted order that makes this possible comes for free from the problem's guarantee that timestamps increase.

## ⏱️ Complexity

**Time:** `O(1)` per `set`, `O(log n)` per `get`

`set` is a dictionary lookup plus an append. `get` is a dictionary lookup plus a binary search over the `n` pairs stored under that key.

**Space:** `O(N)`

where `N` is the total number of `set` calls, because every `(timestamp, value)` pair is stored once.

## 🔑 Key Takeaway

Binary search is not only for finding an exact match. It can also find the **last position that satisfies a condition**: keep every valid candidate in `result` and keep searching to the right.

This problem combines two earlier ideas:

- **Hash map:** `key → data`, the same idea as in Two Sum and Group Anagrams, here to separate the history of each key.
- **Binary search:** the sorted-order search from Binary Search and Koko Eating Bananas, here applied to timestamps.

It is also a **design** problem, like Min Stack: choose the data structure first, then make each method small.

> **Store the history in sorted order → binary search for the last value that is not too late.**
