# 200. Number of Islands

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Grid Graph + Depth-First Search (Flood Fill)**

## 📌 Problem

Given a 2D grid of `"1"` (land) and `"0"` (water), count the **islands**.

An island is a group of land cells connected **horizontally or vertically** (not diagonally).

```text
1 1 0 0 0
1 1 0 0 0
0 0 1 0 0
0 0 0 1 1
```

This grid has `3` islands.

## 💡 Approach

Think of every cell as a node in a graph, with edges to its up, down, left and right neighbours. An island is then one **connected component**, so the answer is the number of components.

1. Keep a `visited` set of cells we have already explored, and an `islands` counter.
2. Scan the grid cell by cell.
3. Skip any cell that is water or already visited.
4. When we find unvisited land, we have discovered a **new island**: increase `islands` and mark the cell visited.
5. Flood-fill that island with a stack: pop a cell, look at its 4 neighbours, and for every neighbour that is inside the grid, is land and is not visited, mark it visited and push it.
6. When the stack is empty, the whole island has been marked, so the scan continues.

```python
for nr, nc in ((row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)):
```

Because every cell of an island is marked as visited, the scan never counts the same island twice. We use an explicit stack instead of recursion so a huge island (up to 90,000 cells) cannot hit Python's recursion limit, and we use a `visited` set so the input grid is left untouched.

## 🔎 Why Use a Visited Set?

A grid is a graph with cycles: from one cell you can walk around a block of land and come back to where you started.

Without remembering visited cells we would loop forever, or count one island many times.

The set gives **O(1) average-case** membership checks, so "have I been here?" is cheap.

## ⏱️ Complexity

**Time:** `O(m * n)`

Every cell is visited at most once by the scan and pushed onto the stack at most once, and each cell checks only 4 neighbours.

**Space:** `O(m * n)`

In the worst case (a grid that is all land) the `visited` set holds every cell, and the stack can also grow to a large part of the grid.

## 🔑 Key Takeaway

Whenever a grid problem asks about **regions, groups or connected areas**, treat the grid as a graph and explore each region once with DFS or BFS.

The general pattern is:

> **Find an unvisited start → explore everything connected to it → count one region.**

This is the first Graphs problem in the journey. The `visited` idea is the same "remember what you have seen" habit from **Two Sum** and **Linked List Cycle**, now applied to a 2D grid of neighbours instead of an array or a list.
