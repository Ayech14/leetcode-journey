"""
Given an array of integers nums containing n + 1 integers where each integer is in the range [1, n] inclusive.

There is only one repeated number in nums, return this repeated number.

You must solve the problem without modifying the array nums and using only constant extra space.

Example 1:

Input: nums = [1,3,4,2,2]
Output: 2

Example 2:

Input: nums = [3,1,3,4,2]
Output: 3

Example 3:

Input: nums = [3,3,3,3,3]
Output: 3

Constraints:

1 <= n <= 10^5

nums.length == n + 1

1 <= nums[i] <= n

All the integers in nums appear only once except for precisely one integer which appears two or more times.

Follow up:

How can we prove that at least one duplicate number must exist in nums?

Can you solve the problem in linear runtime complexity?
"""


from typing import List


class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Treat each index as a node pointing to nums[index].
        # Two indices pointing to the same node create a cycle.
        slow = fast = 0

        # Phase 1: find a meeting point inside the cycle.
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        # Phase 2: the distance from the start to the cycle entrance equals
        # the distance from the meeting point to the entrance.
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
