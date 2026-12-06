# 146. LRU Cache

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Hash Map + Doubly Linked List**

## 📌 Problem

Design a cache with a fixed `capacity` that supports two operations:

- `get(key)` returns the value, or `-1` if the key is missing.
- `put(key, value)` inserts or updates a key. If the cache grows beyond its capacity, the **least recently used** key is evicted.

Both operations must run in `O(1)`.

```text
capacity = 2
put(1, 1)   → {1}
put(2, 2)   → {1, 2}
get(1)      → 1        (1 is now the most recently used)
put(3, 3)   → evicts 2 → {1, 3}
get(2)      → -1
```

Both reading (`get`) and writing (`put`) count as "using" a key.

## 💡 Approach

We need two things at once: **instant lookup by key** and **instant reordering by recency**. No single structure does both, so we combine two:

1. A **hash map** `nodes` maps `key → node`, so we can find any entry in `O(1)`.
2. A **doubly linked list** keeps the entries ordered by recency. The node right after the `left` sentinel is the **least** recently used; the node right before the `right` sentinel is the **most** recently used.

Two dummy sentinel nodes (`left` and `right`) mean we never have to special-case an empty list or the head/tail.

Two small helpers do all the pointer work:

```text
_remove(node)              unlink the node from its neighbours
_insert_most_recent(node)  splice the node in just before `right`
```

**`get(key)`**

1. If the key is not in `nodes`, return `-1`.
2. Otherwise unlink the node and re-insert it as the most recent one.
3. Return its value.

**`put(key, value)`**

1. If the key already exists, unlink its old node.
2. Create a new node, store it in `nodes`, and insert it as the most recent.
3. If `len(nodes) > capacity`, the node at `left.next` is the least recently used. Unlink it and delete its key from `nodes`.

This is why each node stores its **key** too: when we evict a node from the list, we need its key to remove it from the hash map.

## 🔎 Why Use a Doubly Linked List?

To remove a node from the middle of a list in `O(1)`, we must reach its **previous** neighbour as well as its next one. A singly linked list would need an `O(n)` walk to find the previous node. With `prev` and `next` pointers, the node can unlink itself:

```python
node.prev.next = node.next
node.next.prev = node.prev
```

The hash map gives us the node directly, and the doubly linked list lets us move it anywhere instantly.

## ⏱️ Complexity

**Time:** `O(1)` per operation

Dictionary lookups are `O(1)` on average, and unlinking or inserting a node only touches a constant number of pointers.

**Space:** `O(capacity)`

We store at most `capacity` entries, each in one dictionary slot and one list node (plus two sentinels).

## 🔑 Key Takeaway

When one data structure gives fast lookup but poor ordering, and another gives cheap reordering but slow lookup, **combine them** and let each cover the other's weakness:

```text
hash map          → find the node fast
doubly linked list → move or remove the node fast
```

This builds on the linked-list pointer manipulation from **Reverse Linked List** and **Remove Nth Node From End of List**, and on the hash-map lookups from **Two Sum**, now with both working together.

> **Map the key to a node → move the node to the "most recent" end on every use → evict from the "least recent" end when full.**
