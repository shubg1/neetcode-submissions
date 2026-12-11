class Solution:
    def isValid(self, s: str) -> bool:
        res = []
        for i in range(len(s)):
            c = s[i]
            print(res)
            if c in "}])" :
                if c == "}" and res[len(res)] =="{":
                    res.pop()
                elif c == "]" and res[len(res)] =="[":
                    res.pop()
                elif c == ")" and res[len(res)] =="(":
                    res.pop()
            else:
                res.append(c)


     
        
        if len(res)==0:
            
            return True
        else :  return False
        