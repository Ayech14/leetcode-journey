# 230. Kth Smallest Element in a BST

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Binary Search Tree + In-order Traversal (Stack)**

## 📌 Problem

Given the `root` of a binary search tree and an integer `k`, return the **k-th smallest value** (1-indexed) among all node values.

```text
root = [5,3,6,2,4,null,null,1], k = 3

sorted values: 1, 2, 3, 4, 5, 6
answer: 3
```

## 💡 Approach

A BST has one special property: an **in-order traversal (left → node → right) visits the values in sorted order**.

So the k-th smallest value is simply the **k-th node we visit** in an in-order traversal, and we can stop as soon as we reach it.

We do the traversal iteratively with an explicit stack:

1. Start at the `root` with an empty `stack`.
2. Walk as far left as possible, pushing every node on the way. The leftmost node is the smallest value.
3. Pop a node from the stack. This is the next smallest value, so decrement `k`.
4. If `k` reaches `0`, this node is the answer, so return its value.
5. Otherwise move to the popped node's **right child** and repeat from step 2.

```text
        5
       / \
      3   6
     / \
    2   4
   /
  1

visit order: 1, 2, 3, 4, 5, 6
```

Using a stack instead of recursion means a very deep (skewed) tree cannot hit Python's recursion limit.

## 🔎 Why Use In-order Traversal?

The BST rule says everything in the left subtree is smaller than the node and everything in the right subtree is larger.

Visiting **left, then node, then right** at every level therefore produces the values from smallest to largest, with no sorting needed. Stopping early also means we do not process the rest of the tree.

## ⏱️ Complexity

**Time:** `O(h + k)`

We push at most `h` nodes to reach the first (leftmost) node, then each of the following `k` visits does a constant amount of work on average. In the worst case (`k = n`, or a skewed tree) this is `O(n)`.

**Space:** `O(h)`

The stack holds at most one root-to-node path, where `h` is the height of the tree. This is `O(log n)` for a balanced tree and `O(n)` for a skewed one.

## 🔑 Key Takeaway

Whenever a problem about a BST asks for **order** (k-th smallest, sorted values, validation), think **in-order traversal**: it turns the tree into a sorted sequence.

This connects to **Validate Binary Search Tree**, which checks the BST property through value ranges. Here we use the same property in a different way, to read the values in order.

> **BST + order → in-order traversal → stop at the k-th node.**
