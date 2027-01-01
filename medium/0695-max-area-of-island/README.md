# 695. Max Area of Island

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Grid Graph + Depth-First Search (Flood Fill)**

## 📌 Problem

Given a 2D grid of `1` (land) and `0` (water), find the **area of the largest island**.

An island is a group of land cells connected **horizontally or vertically** (not diagonally). Its area is the number of land cells it contains. If there is no land, the answer is `0`.

```text
1 1 0 0
1 0 0 1
0 0 1 1
0 0 0 1
```

The islands have areas `3` and `4`, so the answer is `4`.

## 💡 Approach

This is the same idea as **Number of Islands**, but instead of counting islands we **measure** each one and keep the biggest.

1. Keep a `visited` set of cells already explored, and a `best` value starting at `0`.
2. Scan the grid cell by cell.
3. Skip any cell that is water or already visited.
4. When we find unvisited land, start a new island with `area = 0`, mark the cell visited and push it onto a stack.
5. Flood-fill with the stack: pop a cell, add `1` to `area`, then look at its 4 neighbours. Every neighbour that is inside the grid, is land and is not visited gets marked visited and pushed.
6. When the stack is empty, the whole island has been counted. Update `best = max(best, area)` and continue the scan.

```python
for nr, nc in ((row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)):
```

Every cell is marked visited **when it is pushed**, so it is counted exactly once. We use an explicit stack instead of recursion, and a `visited` set so the input grid is left untouched.

## 🔎 Why Use a Visited Set?

A grid is a graph with cycles: you can walk around a block of land and return to where you started.

Without remembering visited cells we would loop forever, or count the same cell into an island's area more than once.

The set gives **O(1) average-case** membership checks, so "have I been here?" is cheap.

## ⏱️ Complexity

**Time:** `O(m * n)`

Every cell is scanned once and pushed onto the stack at most once, and each popped cell checks only 4 neighbours.

**Space:** `O(m * n)`

In the worst case (all land) the `visited` set holds every cell, and the stack can hold a large part of the grid.

## 🔑 Key Takeaway

Flood fill does not only **find** regions, it can also **measure** them. Count cells while you explore, then compare the total when the region is finished.

The general pattern is:

> **Find an unvisited start → explore everything connected while counting → keep the best total.**

This builds directly on **Number of Islands**: the traversal is identical, only the thing we track changes from "how many regions" to "how big is each region".
