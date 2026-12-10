class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        temp = sorted(nums)
        res = []
        l = 0
        r = len(temp)-1
        sums = 0
        for a in temp:
            if a > temp[l]:
                while l<r:
                    sums= temp[l] + temp[r] + a 
                    print(sums)
                    if sums ==  0 :
                        res.append([temp[l] , temp[r] , a ]) 
                    elif sums > 0:
                        r = r -1
                    elif sums < 0:
                        l = l+1
                    else:
                        l+=1
                        r-=1
            return res