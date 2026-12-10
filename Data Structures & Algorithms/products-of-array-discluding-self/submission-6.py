class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        temp = []
        for x in nums:
            t = 1
            for y in nums:
               
                if x == y:
                    pass
                else : t = t * y
            print(x,t)
            temp.append(t)
        return temp

