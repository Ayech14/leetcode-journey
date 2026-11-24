# 4. Median of Two Sorted Arrays

## 🔴 Difficulty

**Hard**

## 🧠 Pattern

**Binary Search on a Partition**

## 📌 Problem

Given two sorted arrays `nums1` and `nums2`, return the **median** of all their elements combined, in `O(log (m + n))` time.

```text
nums1 = [1, 2]
nums2 = [3, 4]
merged = [1, 2, 3, 4]   → median = (2 + 3) / 2 = 2.5
```

Merging the arrays and picking the middle would be `O(m + n)`, which is too slow for the required bound. We need to find the median **without building the merged array**.

## 💡 Approach

The median splits the combined elements into a **left half** and a **right half** of (almost) equal size, where everything on the left is `<=` everything on the right.

So instead of searching for a value, we search for the **right place to cut** `nums1`.

1. Make `a` the shorter array and `b` the longer one, so we binary search on the smaller array.
2. The left half must contain `half = (m + n + 1) // 2` elements. If we take `i` elements from `a`, we must take `j = half - i` elements from `b`.
3. Binary search `i` between `0` and `m`. For each guess, look at the four values around the cuts:

```text
a_left  = a[i - 1]    a_right = a[i]
b_left  = b[j - 1]    b_right = b[j]
```

   Missing neighbours (cut at the very start or end) use `-inf` / `+inf`.

4. The partition is correct when **`a_left <= b_right`** and **`b_left <= a_right`**. Each array is already sorted, so these two checks are all we need.
   - If the total count is odd, the median is `max(a_left, b_left)`.
   - If it is even, the median is `(max(a_left, b_left) + min(a_right, b_right)) / 2`.
5. Otherwise adjust the search:
   - `a_left > b_right` → we took too many from `a`, so move `high = i - 1`.
   - else → we took too few from `a`, so move `low = i + 1`.

## 🔎 Why Binary Search the Shorter Array?

Once we choose `i`, the value of `j` is **forced** by `half - i`. If `a` were the longer array, `j` could become negative or exceed `n`. Searching the shorter array keeps `j` valid and also makes the search `O(log min(m, n))`.

## ⏱️ Complexity

**Time:** `O(log min(m, n))`

Each step halves the search range over the shorter array, which is even better than the required `O(log (m + n))`.

**Space:** `O(1)`

Only a few index and boundary variables are used. Nothing is merged or copied.

## 🔑 Key Takeaway

Binary search does not always look for a value. Here it looks for **the correct cut position**, and a cheap local check (`a_left <= b_right` and `b_left <= a_right`) tells us which direction to move.

It builds on earlier Binary Search problems like **Koko Eating Bananas**, where we binary searched an answer rather than an element.

> **When the answer is a split point, binary search the split and verify it using the neighbours on both sides.**
