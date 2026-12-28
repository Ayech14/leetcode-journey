# 621. Task Scheduler

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Heap (Max-Heap) + Cooldown Queue**

## 📌 Problem

You are given a list of CPU tasks labeled `A`–`Z` and a cooldown `n`.

Each interval the CPU either runs one task or sits idle. Two tasks with the **same label** must be at least `n` intervals apart.

Return the minimum number of intervals needed to finish every task.

```text
tasks = ["A","A","A","B","B","B"], n = 2

A -> B -> idle -> A -> B -> idle -> A -> B
```

That takes `8` intervals.

## 💡 Approach

Only the **count** of each label matters, so we count the tasks first.

The greedy idea: at every interval, run the ready task that has the **most work left**. Tasks with large counts are the hardest to space out, so we should not leave them for last.

We use two structures:

- A **max-heap** of the remaining counts for tasks that are ready to run. Python only has a min-heap, so we store negated counts.
- A **queue** (`deque`) of tasks that are cooling down, stored as `(time it becomes available, remaining count)`.

Then we simulate time:

1. Increase `time` by `1`.
2. If the heap is not empty, pop the largest count and run it (one fewer left). If work remains, push it onto the cooldown queue with the time `time + n`.
3. If the heap is empty, nothing can run, so we idle. Instead of ticking one interval at a time, we **jump** `time` straight to when the front of the queue becomes available.
4. If the task at the front of the queue is available at the current `time`, move it back into the heap.
5. Repeat until both the heap and the queue are empty.

The final `time` is the answer.

For `["A","A","A","B","B","B"]` with `n = 2`, we run `A`, `B`, then both are cooling down, so we jump forward (the idle slot), run `A`, `B`, jump again, and finish with `A`, `B`. That gives `8`.

## 🔎 Why Use a Heap?

At every step we need the task with the **largest remaining count** among the ones that are ready.

A heap gives us that in `O(log k)`, where `k` is the number of distinct labels, and lets us put tasks back as they finish cooling down.

A queue is the natural fit for the cooldown list because tasks start cooling in time order, so they also **finish cooling in time order**. We only ever need to look at the front.

## ⏱️ Complexity

**Time:** `O(m log k)`

where `m` is the number of tasks and `k` is the number of distinct labels. Each task execution does one heap pop and at most one push. Since `k <= 26`, the `log k` factor is effectively constant.

**Space:** `O(k)`

The counter, the heap and the cooldown queue each hold at most one entry per distinct label.

## 🔑 Key Takeaway

When a problem asks you to repeatedly pick the **most urgent or largest** item, but some items are temporarily unavailable, combine a **max-heap for what is ready** with a **queue for what is waiting**.

This builds on the earlier heap problems:

- **Last Stone Weight:** always take the heaviest stone.
- **Kth Largest Element in an Array:** keep the right elements in a heap.
- **Task Scheduler:** always take the task with the most work left, then park it until it is allowed to run again.

> **Count what you have → run the biggest ready item → park it until it cools down.**
