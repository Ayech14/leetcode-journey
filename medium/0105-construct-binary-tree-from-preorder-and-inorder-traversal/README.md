# 105. Construct Binary Tree from Preorder and Inorder Traversal

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Binary Tree + Hash Map + Divide and Conquer**

## 📌 Problem

You are given two arrays that describe the same binary tree with unique values:

- `preorder`: visit **root → left → right**
- `inorder`: visit **left → root → right**

Rebuild the original tree and return its root.

```text
preorder = [3, 9, 20, 15, 7]
inorder  = [9, 3, 15, 20, 7]
```

produces:

```text
    3
   / \
  9   20
      / \
     15  7
```

## 💡 Approach

Two facts make the tree recoverable:

1. In **preorder**, the first value of any subtree is its **root**.
2. In **inorder**, everything to the left of the root belongs to the **left subtree**, and everything to the right belongs to the **right subtree**.

So for a subtree we know the root from preorder, find its position `mid` in inorder, and that splits the problem into two smaller, identical problems.

The code follows these steps:

1. Build a hash map `value → index in inorder`, so finding `mid` is `O(1)`:

```python
inorder_index = {val: i for i, val in enumerate(inorder)}
```

2. Create the root from `preorder[0]` and push a task onto a stack. Each task stores:

```text
(node, index of node in preorder, inorder range [lo, hi] of its subtree)
```

3. Pop a task and look up `mid = inorder_index[node.val]`.
4. **Left subtree** (`lo < mid`): its root is the very next preorder value, `preorder[pre_i + 1]`. Its inorder range is `[lo, mid - 1]`.
5. **Right subtree** (`mid < hi`): the left subtree has `mid - lo` nodes, and they all come before the right subtree in preorder. So the right root is `preorder[pre_i + 1 + (mid - lo)]`, with inorder range `[mid + 1, hi]`.
6. Push both children as new tasks and repeat until the stack is empty.

An explicit stack is used instead of recursion so a skewed tree with 3000 nodes cannot hit Python's recursion limit.

## 🔎 Why Use a Hash Map?

Every step needs to answer: **"Where is this root in `inorder`?"**

Searching with `inorder.index(...)` costs `O(n)` each time, making the whole solution `O(n²)`.

Since all values are unique, a dictionary can store:

```text
value → index in inorder
```

and answer the question in `O(1)`.

## ⏱️ Complexity

**Time:** `O(n)`

Each node is created and processed exactly once, and each inorder lookup is an `O(1)` dictionary access.

**Space:** `O(n)`

The hash map holds `n` entries, and the stack can hold up to `O(n)` pending tasks in the worst case (besides the output tree itself).

## 🔑 Key Takeaway

Traversal orders carry structure: **preorder tells you the root, inorder tells you how the rest splits around it**. Together they pin down the tree uniquely.

The same idea appears whenever a problem asks you to split a range around a pivot, and a hash map turns the "find the pivot" step from a scan into a lookup, just like **Two Sum** stored `value → index`.

> **Preorder gives the root → inorder splits left from right → repeat on each half.**
