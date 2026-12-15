class Solution:
    def getRow(self, n: int) -> list[int]:
        l = []
        a = [1]
        for i in range(0,n+1):
            a = [1]
            if i>1:
                for j in range(1,i):
                    a.append(l[i-1][j-1] + l[i-1][j])
            if i != 0:
                a.append(1)
            l.append(a)
        return l[-1]
