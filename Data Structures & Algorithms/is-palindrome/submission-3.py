class Solution:
    def isAlphaNumeric(self, ch: str) -> bool:
        if ord(ch) in range(ord('A'),ord('Z')+1):
            return True
        if ord(ch) in range(ord('a'),ord('z')+1):
            return True
        if ord(ch) in range(ord('0'),ord('9')+1):
            return True
        
        return False

    def isPalindrome(self, s: str) -> bool:
        
        i = 0
        j = len(s) - 1

        while i < j:
            if self.isAlphaNumeric(s[i]) == False:
                i += 1
            if self.isAlphaNumeric(s[j]) == False:
                j -= 1
            if self.isAlphaNumeric(s[i]) == True and self.isAlphaNumeric(s[j]) == True:
                if s[i].lower() != s[j].lower():
                    return False
                i += 1
                j -= 1
        
        return True