class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        val = float("inf")
        s = sum(nums)
        n = len(nums)
        l = 0
        r = s
        ind = 0
        for i in range(n):
            l += nums[i]
            r -= nums[i]
            a = l//(i+1)
            #if l/(i+1) - a >=.5:
            #   a+=1
            if i != n-1:
                b = r//(n-i-1)
            else:
                b = 0
            if max(a,b) - min(a,b) < val:
                val = max(a,b)-min(a,b)
                ind = i
        return ind

