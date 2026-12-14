# 572. Subtree of Another Tree

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Binary Tree + Tree Traversal + Same Tree Check**

## 📌 Problem

Given the roots of two binary trees `root` and `subRoot`, determine whether `root` contains a subtree that has **exactly the same structure and node values** as `subRoot`.

A subtree is a node together with **all** of its descendants. The whole tree also counts as a subtree of itself.

For example:

```text
root    = [3, 4, 5, 1, 2]
subRoot = [4, 1, 2]
```

The subtree starting at node `4` is `[4, 1, 2]`, so the answer is `true`.

However, if `root = [3, 4, 5, 1, 2, null, null, null, null, 0]`, the node `4` has an extra child `0` below it, so its subtree is **not** identical to `subRoot` and the answer is `false`.

## 💡 Approach

The idea is to split the problem into two smaller ones:

1. **Where could `subRoot` start?** Visit every node of `root`.
2. **Is the tree starting here identical to `subRoot`?** Compare the two trees node by node.

Step by step:

1. Put `root` on a stack and repeatedly pop a node (a traversal of every node in `root`).
2. Skip empty (`None`) nodes.
3. If the node's value equals `subRoot.val`, it is a candidate. Run `isSameTree(node, subRoot)` on it.
4. If the comparison succeeds, return `True`.
5. Otherwise push the node's `left` and `right` children and continue.
6. If the stack becomes empty without a match, return `False`.

The helper `isSameTree` is the same idea as the **Same Tree** problem. It keeps a stack of pairs `(a, b)`:

```text
both None                       -> fine, keep going
only one None, or values differ -> not the same, return False
otherwise                       -> compare (a.left, b.left) and (a.right, b.right)
```

If every pair is fine, the trees are identical.

Both parts use an explicit stack instead of recursion. `root` can have up to `2000` nodes, so a skewed tree could be deeper than Python's default recursion limit.

## 🔎 Why Check the Value First?

Comparing `node.val == subRoot.val` is a cheap test that quickly rules out most nodes. Only nodes that could possibly be the root of `subRoot` trigger the full comparison.

Matching values alone is **not enough**, though. The full `isSameTree` comparison is needed to check that the structure and every descendant match too, including the missing children (`None`).

## ⏱️ Complexity

**Time:** `O(m * n)`

where `m` is the number of nodes in `root` and `n` is the number of nodes in `subRoot`. We visit each of the `m` nodes, and in the worst case each one starts a comparison that walks up to `n` nodes of `subRoot`.

**Space:** `O(m + n)`

The traversal stack can hold up to `O(m)` nodes and the comparison stack up to `O(n)` pairs.

## 🔑 Key Takeaway

When a problem asks whether one tree **appears inside** another, break it into two jobs:

- **Traverse** the big tree to find every possible starting point.
- **Compare** from each starting point with a helper you already know.

The helper here is exactly **Same Tree** (`0100`), so this problem is a nice example of building a new solution out of an earlier one. It also builds on the tree traversals from **Invert Binary Tree**, **Maximum Depth of Binary Tree** and **Balanced Binary Tree**.

> **Visit every node → ask "is the tree from here identical?" → return as soon as one is.**
