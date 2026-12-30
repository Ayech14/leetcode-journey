# 295. Find Median from Data Stream

## 🔴 Difficulty

**Hard**

## 🧠 Pattern

**Two Heaps (Max-Heap + Min-Heap)**

## 📌 Problem

Design a `MedianFinder` that receives numbers one at a time and can report the **median** of everything seen so far.

- `addNum(num)` adds a number to the stream.
- `findMedian()` returns the middle value, or the mean of the two middle values when the count is even.

```text
addNum(1)     → [1]
addNum(2)     → [1, 2]
findMedian()  → 1.5
addNum(3)     → [1, 2, 3]
findMedian()  → 2.0
```

Keeping a sorted list would make every insertion `O(n)`. We want something much cheaper.

## 💡 Approach

The median only depends on the **middle** of the sorted data, so we never need the whole thing sorted. We split the numbers into two halves and keep just the edge of each half easy to reach:

1. `small` holds the **smaller half**. It is a **max-heap**, so its top is the largest of the small numbers. Python's `heapq` is a min-heap, so we store negated values.
2. `large` holds the **larger half**. It is a normal **min-heap**, so `large[0]` is the smallest of the large numbers.

We keep two invariants:

```text
every value in small <= every value in large
len(small) == len(large)   or   len(small) == len(large) + 1
```

**`addNum(num)`**

1. Push `num` into `small`.
2. Pop the largest value from `small` and push it into `large`. This guarantees nothing in `large` is smaller than anything in `small`, even if `num` was a big value.
3. If `large` now has more elements than `small`, move its smallest value back into `small` to restore the sizes.

**`findMedian()`**

- If `small` has one extra element, the median is its top: `-small[0]`.
- Otherwise the counts are equal, and the median is the average of the two tops: `(-small[0] + large[0]) / 2`.

```text
stream: 1, 2, 3
after 1 → small = [1]      large = []
after 2 → small = [1]      large = [2]      median = 1.5
after 3 → small = [2, 1]   large = [3]      median = 2.0
```

## 🔎 Why Use Two Heaps?

A heap gives instant access to **one extreme** (the min or the max) and `O(log n)` insertion. The median sits exactly where the two halves meet, and that boundary is the **max of the lower half** and the **min of the upper half**.

So one max-heap plus one min-heap puts both boundary values at the top of a heap. We can read the median in `O(1)`, and each new number only costs a few `O(log n)` heap operations.

## ⏱️ Complexity

**Time:** `addNum` is `O(log n)`, `findMedian` is `O(1)`

Each `addNum` does at most three heap pushes and pops, each costing `O(log n)`. `findMedian` only reads the top of each heap.

**Space:** `O(n)`

Every number added to the stream is stored in exactly one of the two heaps.

## 🔑 Key Takeaway

When you need a value that sits in the **middle** of changing data, split the data at that point and keep the two boundary values on top of two heaps.

This extends the heap work from **Kth Largest Element in a Stream** and **Last Stone Weight**: there one heap tracked one extreme, here two opposite heaps track both sides of the median. Negating values to turn Python's min-heap into a max-heap is the same trick used for a max-heap in **Last Stone Weight**.

> **Lower half in a max-heap → upper half in a min-heap → keep them balanced → the median is at the tops.**
