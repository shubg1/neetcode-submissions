class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)-1):
            for y in range(i+1,len(numbers)-1):
                if numbers[i] + numbers[y] == target :
                    return [i+1,y+1]
                else: pass

        return []


           