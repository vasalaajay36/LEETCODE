class Solution:
    def secondHighest(self, s: str) -> int:
        a,b = -1,-1
        for i in s:
            if i.isdigit():
                if int(i) > a:
                    b=a
                    a = int(i)
                elif int(i) > b and int(i) <a:
                    b = int(i)
        return b
        