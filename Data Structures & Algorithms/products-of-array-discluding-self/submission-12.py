class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        temp = []
        for x in nums:
            t = 1
            for y in nums:
               
                if x == y:
                    continue
                if y == 0:
                    t = 0
                    # print(t)

                t = t * y
                # print(t)
            temp.append(t)
        return temp

