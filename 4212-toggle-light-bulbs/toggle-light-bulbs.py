class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        l = [0]*101
        for i in range(len(bulbs)):
            l[bulbs[i]] +=1
        k = []
        for i in range(101):
            if l[i]%2 ==1:
                k.append(i)
        return k
        