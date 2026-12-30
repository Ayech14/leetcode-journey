# 355. Design Twitter

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Hash Map + Max-Heap (Design, Merge of Sorted Lists)**

## 📌 Problem

Design a simplified Twitter with four operations:

- `postTweet(userId, tweetId)` posts a tweet.
- `follow(followerId, followeeId)` and `unfollow(followerId, followeeId)` change who a user follows.
- `getNewsFeed(userId)` returns the **10 most recent tweets** posted by the user or by anyone they follow, newest first.

For example:

```text
postTweet(1, 5)
getNewsFeed(1)   → [5]
follow(1, 2)
postTweet(2, 6)
getNewsFeed(1)   → [6, 5]
unfollow(1, 2)
getNewsFeed(1)   → [5]
```

## 💡 Approach

We keep three pieces of state:

```text
self.time       → a counter that increases with every tweet
self.tweets     → userId → [(time, tweetId), ...]   (oldest first)
self.following  → userId → set of followed userIds
```

**`postTweet`** appends `(time, tweetId)` to the user's list and increments the counter. Since time only goes up, **each user's list is already sorted by recency**.

**`follow` / `unfollow`** add to or discard from the user's set. `discard` does nothing if the user was not followed, so no extra check is needed.

**`getNewsFeed`** is a merge of several sorted lists, where we only need the first 10 results:

1. Build the set of users to read: everyone followed, plus the user themself.
2. For each of those users that has tweets, push their **newest** tweet onto a heap as `(-time, tweetId, user, index)`. Python's `heapq` is a min-heap, so negating the time makes the most recent tweet come out first.
3. Pop the heap until it is empty or the feed has 10 tweets:
   - Add the popped `tweetId` to the feed.
   - If that user has an older tweet (`index > 0`), push it onto the heap.
4. Return the feed.

For example, with user 1 following user 2:

```text
user 1 tweets: t0 (id 5)
user 2 tweets: t1 (id 6)

heap starts with  (-0, 5), (-1, 6)
pop → (-1, 6)  feed = [6]
pop → (-0, 5)  feed = [6, 5]
```

## 🔎 Why Use a Heap?

The simple idea is to collect every tweet of every followed user, sort them and take 10. That does a lot of work when users have thousands of tweets and we only want 10.

Because each user's list is already sorted, the newest overall tweet must be **the newest tweet of one of the users**. The heap always holds exactly one candidate per user, so popping it gives the next most recent tweet. We never look further back than the 10 tweets we return, plus one candidate per user.

## ⏱️ Complexity

**Time:** `O(1)` for `postTweet`, `follow` and `unfollow`; `O(f + 10 log f)` for `getNewsFeed`

where `f` is the number of users read (followed users plus the user). Building the heap takes `O(f)` and each of the at most 10 pops and pushes costs `O(log f)`.

**Space:** `O(T + F)`

where `T` is the total number of tweets and `F` is the total number of follow relationships. A single `getNewsFeed` call uses an extra `O(f)` for its heap.

## 🔑 Key Takeaway

When several lists are **already sorted** and you only need the top few items overall, don't merge everything. Keep **one candidate per list in a heap**, pop the best, and replace it with the next item from the same list.

This is the same merge idea as Merge k Sorted Lists, and the "keep only what you need" thinking of Kth Largest Element in an Array. As in Time Based Key-Value Store and Min Stack, it is also a **design** problem: pick the data structures first, then each method stays small.

> **Keep each source sorted → put one candidate per source in a heap → pop the best and refill from the same source.**
