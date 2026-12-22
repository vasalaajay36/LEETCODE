class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        l = [0]*26
        m = 0
        for i in range(len(s)):
            l[ord(s[i]) - ord('a')]+=1
        l.sort(reverse = True)
        for i in range(k,20):
            m+=l[i]
        return m 