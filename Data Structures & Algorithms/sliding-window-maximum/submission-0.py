from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        output = []
        left = 0
        currentMax = nums[0]
        q = deque()
        for right, num in enumerate(nums):
            if right-left+1<k:
                while q and nums[right]>nums[q[-1]]:
                    q.pop()
                q.append(right)
                continue
            if q and left>q[0]:
                q.popleft()
            while q and nums[right]>nums[q[-1]]:
                q.pop()
            q.append(right)
            output.append(nums[q[0]])
            left+=1
        return output
            
