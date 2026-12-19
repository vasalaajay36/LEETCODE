class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)
        m = 0
        l = cardPoints[n-k:]
        l = l+cardPoints
        left,right = 0,0
        s = 0
        for i in range(2*k):

            if right-left <k:
                s += l[right]
                right += 1
            elif right - left == k:
                s += l[right]
                s -= l[left]
                left+=1
                right +=1
            m = max(s,m)
        return m

