class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        s = 0
        if k == 1:
            return max(nums)/1
        left , right, m = 0,0, float('-inf')
        for i in range(len(nums)):
            if right-left < k:
                s+= nums[i]
                right+=1
            if right - left == k:
                m = max(m,s/k)
                s -= nums[left]
                left+=1
                
        return m
        