class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        a = len(s1)
        b = len(s2)
        if b<a:
            return False
        l = [0]*26
        left,right = 0,0
        target = [0]*26
        for i in range(a):
            target[ord(s1[i])- ord('a')]+=1
        
        for i in range(b):
            if l == target:
                return True
            # l[ord(s2[i]) - ord('a')] +=1
            # right +=1
            if right-left == a:
                l[ord(s2[left])-ord('a')] -=1
                left +=1
            l[ord(s2[i]) - ord('a')] +=1
            right +=1
            if l == target:
                return True
        return False

        