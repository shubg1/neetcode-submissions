class Solution:
    def isPalindrome(self, s: str) -> bool:
        print(s.lower())
        if s[::-1].lower() == s:
            return True
        else :
            return False
        # for i in range(int(len(s)/2)):
        #     if print(s[i] == s[len(s)-i-1]):
        #         pass
        #     else : return False
        # return True
