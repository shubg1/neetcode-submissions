class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        temp = sorted(nums)
        t = 0
        if len(temp) > 1:
            for i in range(len(temp)-1):
                if temp[i+1] - temp[i] == 1 or  temp[i+1] - temp[i] == 0:
                    t = t+1
        elif len(temp) == 0: 
            t = 0
        else: t = 1
        print(t)
        return t