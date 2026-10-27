class Solution:
    def createGrid(self, n: int, m: int) -> list[str]:
        l = []
        k = 0
        for i in range(n):
            if i == n-1:
                l.append('.'*(m))
            else:
                if m == 1:
                    l.append(".")
                else:
                    x = '.'+ '#'*(m-1)
                    l.append(x)
        return l