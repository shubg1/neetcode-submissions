class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        temp = []
        for x in nums:
            t = 1
            for y in nums:
               
                if x == y and x!=0:
                    continue
                if y == 0:
                    t = 0
                   

                t = t * y
               
            temp.append(t)
        return temp

