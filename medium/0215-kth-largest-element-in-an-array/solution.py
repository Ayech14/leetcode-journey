"""
Given an integer array nums and an integer k, return the k^th largest element in the array.

Note that it is the k^th largest element in the sorted order, not the k^th distinct element.

Can you solve it without sorting?

Example 1:

Input: nums = [3,2,1,5,6,4], k = 2
Output: 5

Example 2:

Input: nums = [3,2,3,1,2,4,5,5,6], k = 4
Output: 4

Constraints:

1 <= k <= nums.length <= 10^5

-10^4 <= nums[i] <= 10^4
"""

import heapq
from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Min-heap holding the k largest values seen so far.
        heap = []

        for num in nums:
            heapq.heappush(heap, num)
            # Too many values: drop the smallest, it cannot be the answer.
            if len(heap) > k:
                heapq.heappop(heap)

        # The smallest of the k largest is the k-th largest.
        return heap[0]
