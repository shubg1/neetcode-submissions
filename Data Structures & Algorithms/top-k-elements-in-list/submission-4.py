class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        temp = {}
        res = [];
        for i in nums:
            if i in temp:
                temp[i] = temp[i] + 1
            else:
                temp[i] = 1
        print(temp)
        for key in (temp):
            print(key)
            if temp[key] >= k :
                res.append(key)
        return res