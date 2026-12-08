from typing import List
from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        dq = deque()
        for i, num in enumerate(nums):
            if i + 1 < k: # no popping indexes <= i - k
                while len(dq) > 0 and dq[-1][1] <= num:
                    dq.pop()
                dq.append((i,num))
            elif i + 1 >= k:
                while len(dq) > 0 and dq[0][0] <= i - k:
                    dq.popleft()
                while len(dq) > 0 and dq[-1][1] <= num:
                    dq.pop()
                dq.append((i,num))           
                result.append(dq[0][1])         
        return result
                
nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3

nums = [1]
k = 1

print(Solution().maxSlidingWindow(nums,k))        