class Solution:
    def minWindow(self, s: str, t: str) -> str:
        a = len(s)
        b = len(t)
        arr = [0]*256
        l,r = 0,0
        for i in range(b):
            arr[ord(t[i])] +=1
        
        m = float('inf')
        c,start = 0,0
        for i in range(a):
            arr[ord(s[i])] -=1
            if arr[ord(s[i])] >= 0:
                c+=1
                # arr[ord(s[i])] -=1
            r+=1
            while c >= b:
                arr[ord(s[l])] +=1
                # l+=1
                if arr[ord(s[l])] >0:
                    c-=1
                if r-l <m:
                    m = r-l
                    start = l
                l+=1

        if l == 0:
            return ''
        return s[start:start+m]