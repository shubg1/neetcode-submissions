class Solution:
    def isValid(self, s: str) -> bool:
        if "{}" in s or  "[]" in s or  "()" in s  :
            s=s.replace("{}","")
            s=s.replace("[]","")
            s = s.replace("()","")
        
        if s == '':
            return True
        else :  return False
        