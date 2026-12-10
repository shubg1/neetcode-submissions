class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        set1 = sorted(s1)
        print(set1)
        for i in range(len(s2)-len(s1)+1):
            print(i)
            if set1==sorted(s2[i:i+len(s1)]):
                print(set1,s2[i:i+len(s1)])
                return True
        return False

