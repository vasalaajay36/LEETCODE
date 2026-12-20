class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left,right = 0,0
        s = 0
        m = float('inf')
        for i in range(len(nums)):
            # if s< target:
            s+= nums[i]
            right +=1
            while s >= target:
                s -= nums[left]
                m = min(right-left,m)
                left += 1
                # m = min(right-left,m)
        return m if m != float('inf') else 0