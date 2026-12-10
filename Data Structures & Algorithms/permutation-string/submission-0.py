class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        set1 = sorted(s1)
        print(set1)
        for i in range(len(s2)-2):
            if set1==sorted(s2[i:i+2]):
                return True
        return False

