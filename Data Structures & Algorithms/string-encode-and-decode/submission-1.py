class Solution:

    def encode(self, strs: List[str]) -> str:
        temp =''
        for items in strs:
            temp = temp + items+'#' 
        return temp
    def decode(self, s: str) -> List[str]:
        temp=''
        arr = []
        for items in s:
            if items == '#':
                arr.append(temp)
                temp = ''
            else:
               temp+=items 
            
        # x = ','.join(s)
        return arr