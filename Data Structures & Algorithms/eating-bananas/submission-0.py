class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        res = r
        m = 0
        while(l<=r):
            m = (l + r)//2
            hours = 0
            for p in piles:
                hours+=math.ceil(p/m)


            if hours>h:
                l = m+1
            elif hours <= h:
                res = min(res,m)
                r = m-1
            

        print(m)
        return res