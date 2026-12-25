class Solution:
    def s(self, nums: List[int], k: int) -> int:
        left = 0
        c,s = 0,0
        for right in range(len(nums)):
            if nums[right] %2 ==1:
                c+=1
            while c>k:
                if nums[left] %2 == 1:
                    c-=1
                left +=1
            s += right-left+1
        return s
    def numberOfSubarrays(self,nums,k):
        return self.s(nums,k) - self.s(nums,k-1)