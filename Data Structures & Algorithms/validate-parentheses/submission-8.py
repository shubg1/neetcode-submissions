class Solution:
    def isValid(self, s: str) -> bool:
        res = []
        for i in range(len(s)):
            c = s[i]
            
            if c in "}])" and len(res)>0 :
                if c == "}" and res[len(res)-1] =="{":
                    res.pop()
                elif c == "]" and res[len(res)-1] =="[":
                    print('----',c)
                    print('---',res)
                    res.pop()
                elif c == ")" and res[len(res)-1] =="(":
                    res.pop()
                else:res.append(c)
            else:
                
                res.append(c)
            print(c)
            print(res)


     
        
        if len(res)==0:
            
            return True
        else :  return False
        