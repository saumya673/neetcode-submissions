class Solution:
    def isAlphaNumeric(self, ch: str) -> bool:
        if ('A' <= ch <= 'Z' or 'a' <= ch <= 'z' or '0' <= ch <= '9'):
            return True
        
        return False

    def isPalindrome(self, s: str) -> bool:
        
        i = 0
        j = len(s) - 1

    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1

        while i < j:
            while i < j and not self.isAlphaNumeric(s[i]):
                i += 1
            while i < j and not self.isAlphaNumeric(s[j]):
                j -= 1

            if s[i].lower() != s[j].lower():
                return False
            i += 1
            j -= 1

        return True