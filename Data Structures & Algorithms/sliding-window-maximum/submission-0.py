class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        from collections import deque
from typing import List


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()  # stores indices, keeping nums[dq[i]] strictly/monotonically decreasing
        res = []

        for r in range(len(nums)):
            # 1. Remove indices outside the current window [r - k + 1, r]
            while dq and dq[0] <= r - k:
                dq.popleft()

            # 2. Pop smaller elements from the back since nums[r] dominates them
            while dq and nums[dq[-1]] <= nums[r]:
                dq.pop()

            dq.append(r)

            # 3. Record window maximum once the first window of size k is complete
            if r >= k - 1:
                res.append(nums[dq[0]])

        return res
        
